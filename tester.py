
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Github-Gemini Subscription Builder
Version: 2.0 - Stability & Quality Engine

Pipeline:
Download -> Parse -> Deduplicate -> Xray readiness
-> Multi-sample latency -> Stability analysis
-> Gemini deep check with retry -> Quality battery
-> GreyNoise -> Quality ranking -> Subscription output

Python stdlib only.
"""

import argparse
import base64
import concurrent.futures
import json
import math
import os
import re
import shutil
import socket
import statistics
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

# ============================================================
# CONSTANTS
# ============================================================

SCHEMES = ("vless://", "vmess://", "trojan://")

CURL = "curl.exe" if os.name == "nt" else "curl"

FLAG_GEMINI = "\u264a"
FLAG_BELIZE = "\U0001f1e7\U0001f1ff"
FLAG_WORLD = "\U0001f310"

DEFAULT_ALLOWED = {
    "US", "CA", "DE", "FR", "NL", "GB", "CH", "NO",
    "TR", "AE", "SG", "AU", "NZ", "FI", "SE", "IE", "BE"
}

UNSUPPORTED_GEMINI_COUNTRIES = {
    "RU", "IR", "CN", "KP", "CU", "SY", "BY"
}

BLOCKED_PATTERNS = (
    "not supported in your country",
    "isn't supported in your country",
    "not currently available in your country",
    "isn't currently available in your country",
    "not available in your country",
    "isn't available in your country",
    "can't be reached from your location",
    "location is not supported",
    "unsupported country",
    "unsupported location",
    "unsupported region",
    "service not available in your country",
    "not available in your region",
    "isn't available in your region",
)

TRANSIENT_HTTP_CODES = {"429", "500", "502", "503", "504"}

MIN_GEMINI_HTML_LEN = 2500

XRAY_CANDIDATES_WIN = [
    r"C:\Program Files\FlyFrogLLC\Happ\core\xray.exe",
    r"C:\v2rayN\bin\Xray\xray.exe",
    r"C:\v2rayN\xray\xray.exe",
]

# ============================================================
# GLOBAL SETTINGS
# ============================================================

_print_lock = threading.Lock()
_tls = threading.local()
_idx_lock = threading.Lock()
_next_idx = [0]


def tprint(message):
    with _print_lock:
        print(message, flush=True)


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


# ============================================================
# CONFIGURATION
# ============================================================

def load_settings(path):
    if not os.path.isfile(path):
        return {}

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_settings(settings, args):
    return {
        "workers": args.workers or int(settings.get("workers", 16)),
        "max_latency_ms": int(settings.get("max_latency_ms", 5000)),
        "gemini_timeout_s": int(settings.get("gemini_timeout_s", 6)),
        "base_port": int(settings.get("base_port", 28100)),
        "max_configs": args.max_configs or int(settings.get("max_configs", 20000)),
        "runtime_budget_min": float(settings.get("runtime_budget_min", 90)),
        "include_alive_no_gemini": bool(
            settings.get("include_alive_no_gemini", True)
        ),
        "require_fingerprint": bool(
            settings.get("require_fingerprint", False)
        ),
        "greynoise_filter": bool(settings.get("greynoise_filter", True)),
        "greynoise_block_classifications": set(
            x.lower() for x in settings.get(
                "greynoise_block_classifications",
                ["suspicious", "malicious"]
            )
        ),

        # Multi-sample latency
        "ping_samples": int(settings.get("ping_samples", 5)),
        "ping_min_success": int(settings.get("ping_min_success", 3)),
        "ping_interval_s": float(settings.get("ping_interval_s", 0.25)),
        "ping_sample_timeout_s": float(
            settings.get("ping_sample_timeout_s", 5)
        ),
        "ping_p95_max_ms": float(settings.get("ping_p95_max_ms", 8000)),

        # Gemini retry
        "gemini_retry": int(settings.get("gemini_retry", 1)),
        "gemini_retry_delay_s": float(
            settings.get("gemini_retry_delay_s", 1)
        ),

        # Quality battery
        "quality": {
            "enabled": bool(settings.get("quality_test", True)),
            "ka_requests": int(settings.get("ka_requests", 6)),
            "ka_req_timeout": int(settings.get("ka_req_timeout", 2)),
            "ka_spread": float(settings.get("ka_spread", 8)),
            "dl_bytes": int(settings.get("dl_bytes", 2500000)),
            "dl_min_bps": int(settings.get("dl_min_bps", 30000)),
            "dl_stall": int(settings.get("dl_stall_secs", 3)),
            "dl_max": int(settings.get("dl_max_secs", 12)),
            "up_bytes": int(settings.get("up_bytes", 524288)),
            "up_max": int(settings.get("up_max_secs", 10)),
        }
    }


# ============================================================
# GENERAL HELPERS
# ============================================================

def b64_decode(value):
    value = value.strip().rstrip("=")
    value += "=" * ((4 - len(value) % 4) % 4)
    return base64.b64decode(value).decode("utf-8", "ignore")


def flag_of(country):
    country = (country or "").upper()

    if len(country) == 2 and country.isalpha() and country.isascii():
        return (
            chr(0x1F1E6 + ord(country[0]) - 65) +
            chr(0x1F1E6 + ord(country[1]) - 65)
        )

    return FLAG_WORLD


def split_host_port(value):
    value = value.strip()

    if value.startswith("["):
        host, _, rest = value[1:].partition("]")
        return host, int(rest.lstrip(":"))

    host, _, port = value.rpartition(":")
    return host, int(port)


def parse_params(query):
    return {
        k.lower(): urllib.parse.unquote(v)
        for k, _, v in (
            part.partition("=") for part in query.split("&")
        )
        if k
    }


def find_xray(explicit=None):
    if explicit:
        return explicit if os.path.isfile(explicit) else None

    for path in XRAY_CANDIDATES_WIN:
        if os.path.isfile(path):
            return path

    for path in (
        "./bin/xray", "./bin/xray.exe",
        "./xray", "./xray.exe"
    ):
        if os.path.isfile(path):
            return os.path.abspath(path)

    binary = "xray.exe" if os.name == "nt" else "xray"
    return shutil.which(binary)


def worker_index():
    idx = getattr(_tls, "idx", None)

    if idx is None:
        with _idx_lock:
            idx = _next_idx[0]
            _next_idx[0] += 1

        _tls.idx = idx

    return idx


# ============================================================
# LINK PARSERS
# ============================================================

def parse_vless(link):
    raw = link[8:].split("#", 1)[0]

    if "@" not in raw:
        return None

    uuid, rest = raw.rsplit("@", 1)
    hp, _, query = rest.partition("?")

    addr, port = split_host_port(hp)
    p = parse_params(query)

    net = p.get("type", "tcp")
    if net in ("h2", "http"):
        net = "http"

    sec = p.get("security", "none")
    sni = p.get("sni") or addr
    fp = p.get("fp", "")
    path = p.get("path", "/")

    user = {"id": uuid, "encryption": "none"}

    if p.get("flow"):
        user["flow"] = p["flow"]

    outbound = {
        "tag": "proxy",
        "protocol": "vless",
        "settings": {
            "vnext": [{
                "address": addr,
                "port": port,
                "users": [user]
            }]
        },
        "streamSettings": {
            "network": net,
            "security": sec
        }
    }

    ss = outbound["streamSettings"]

    if sec == "reality":
        ss["realitySettings"] = {
            "show": False,
            "fingerprint": fp or "chrome",
            "serverName": sni,
            "publicKey": p.get("pbk", ""),
            "shortId": p.get("sid", "")
        }

    elif sec == "tls":
        tls = {
            "serverName": sni,
            "allowInsecure": True
        }

        if fp:
            tls["fingerprint"] = fp

        ss["tlsSettings"] = tls

    if net == "ws":
        ws = {"path": path, "headers": {}}

        if p.get("host"):
            ws["headers"]["Host"] = p["host"]

        ss["wsSettings"] = ws

    elif net == "grpc":
        ss["grpcSettings"] = {
            "serviceName": p.get("servicename", path).lstrip("/"),
            "multiMode": False
        }

    elif net == "httpupgrade":
        hu = {"path": path}

        if p.get("host"):
            hu["host"] = p["host"]

        ss["httpupgradeSettings"] = hu

    elif net == "http":
        hs = {"path": path}

        if p.get("host"):
            hs["host"] = [p["host"]]

        ss["httpSettings"] = hs

    return outbound


def parse_vmess(link):
    try:
        obj = json.loads(b64_decode(link[8:]))
    except Exception:
        return None

    addr = obj.get("add", "")

    if not addr:
        return None

    port = int(obj.get("port", 443))
    net = obj.get("net") or "tcp"

    if net in ("h2", "http"):
        net = "http"

    sec = obj.get("tls") or "none"

    outbound = {
        "tag": "proxy",
        "protocol": "vmess",
        "settings": {
            "vnext": [{
                "address": addr,
                "port": port,
                "users": [{
                    "id": obj.get("id", ""),
                    "alterId": int(obj.get("aid") or 0),
                    "security": "auto"
                }]
            }]
        },
        "streamSettings": {
            "network": net,
            "security": sec
        }
    }

    ss = outbound["streamSettings"]

    if sec == "tls":
        tls = {
            "serverName": obj.get("sni") or obj.get("host") or addr,
            "allowInsecure": True
        }

        if obj.get("fp"):
            tls["fingerprint"] = obj["fp"]

        ss["tlsSettings"] = tls

    if net == "ws":
        ws = {"path": obj.get("path") or "/", "headers": {}}

        if obj.get("host"):
            ws["headers"]["Host"] = obj["host"]

        ss["wsSettings"] = ws

    elif net == "grpc":
        ss["grpcSettings"] = {
            "serviceName": (obj.get("path") or "").lstrip("/"),
            "multiMode": False
        }

    elif net == "http":
        hs = {"path": obj.get("path") or "/"}

        if obj.get("host"):
            hs["host"] = [obj["host"]]

        ss["httpSettings"] = hs

    return outbound


def parse_trojan(link):
    raw = link[9:].split("#", 1)[0]

    if "@" not in raw:
        return None

    password, rest = raw.rsplit("@", 1)
    hp, _, query = rest.partition("?")

    addr, port = split_host_port(hp)
    p = parse_params(query)

    net = p.get("type", "tcp")

    if net in ("h2", "http"):
        net = "http"

    tls = {
        "serverName": p.get("sni") or addr,
        "allowInsecure": True
    }

    if p.get("fp"):
        tls["fingerprint"] = p["fp"]

    outbound = {
        "tag": "proxy",
        "protocol": "trojan",
        "settings": {
            "servers": [{
                "address": addr,
                "port": port,
                "password": urllib.parse.unquote(password)
            }]
        },
        "streamSettings": {
            "network": net,
            "security": "tls",
            "tlsSettings": tls
        }
    }

    if net == "ws":
        ws = {"path": p.get("path", "/"), "headers": {}}

        if p.get("host"):
            ws["headers"]["Host"] = p["host"]

        outbound["streamSettings"]["wsSettings"] = ws

    elif net == "http":
        hs = {"path": p.get("path", "/")}

        if p.get("host"):
            hs["host"] = [p["host"]]

        outbound["streamSettings"]["httpSettings"] = hs

    return outbound


PARSERS = {
    "vless://": parse_vless,
    "vmess://": parse_vmess,
    "trojan://": parse_trojan
}


def link_outbound(link):
    for scheme, parser in PARSERS.items():
        if link.startswith(scheme):
            try:
                return parser(link)
            except Exception:
                return None

    return None


# ============================================================
# REMARKS AND DEDUPLICATION
# ============================================================

def link_remark(link, fallback):
    if "#" in link:
        name = urllib.parse.unquote(link.split("#", 1)[1]).strip()
        if name:
            return name

    if link.startswith("vmess://"):
        try:
            return (
                json.loads(b64_decode(link[8:])).get("ps") or ""
            ).strip()
        except Exception:
            pass

    return fallback


def strip_old_prefix(name):
    return re.sub(
        r"^[A-Z]{2}\S{0,6}-\s*", "", name
    ).strip() or "node"


def build_prefix(country, gemini_ok):
    country = (country or "ZZ").upper()
    flag = flag_of(country)

    if gemini_ok:
        if country == "US":
            return f"{FLAG_BELIZE}US{flag}{FLAG_GEMINI}Gemini-"

        return f"{country}{flag}{FLAG_GEMINI}Gemini-"

    return f"{country}{flag}-"


def rename_link(raw, new_name):
    if raw.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(raw[8:].split("#", 1)[0]))
            obj["ps"] = new_name

            payload = json.dumps(
                obj, separators=(",", ":"), ensure_ascii=False
            )

            return "vmess://" + base64.b64encode(
                payload.encode("utf-8")
            ).decode()

        except Exception:
            return raw

    clean = raw.split("#", 1)[0]

    return clean + "#" + urllib.parse.quote(new_name, safe="")


def dedup_signature(link):
    body = link.split("#", 1)[0].strip()

    if link.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(body[8:]))

            return (
                f"vmess://{obj.get('add')}:{obj.get('port')}:"
                f"{obj.get('id')}"
            )
        except Exception:
            return body

    return body


def link_has_fp(link):
    if link.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(link[8:].split("#", 1)[0]))
            return obj.get("tls") == "reality" or bool(obj.get("fp"))
        except Exception:
            return False

    query = link.split("?", 1)[1] if "?" in link else ""
    p = parse_params(query.split("#", 1)[0])

    return p.get("security") == "reality" or bool(p.get("fp"))


_FP_PRIORITY = {
    "chrome": 0,
    "firefox": 1,
    "safari": 2,
    "ios": 3,
    "android": 4,
    "edge": 5,
    "360": 6,
    "qq": 7,
    "random": 8,
    "randomized": 9
}


def fp_priority(link):
    if link.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(link[8:].split("#", 1)[0]))
        except Exception:
            return 100

        real = obj.get("tls") == "reality"
        fp = (obj.get("fp") or ("chrome" if real else "")).lower()

        return _FP_PRIORITY.get(fp, 10) if fp else 100

    p = parse_params(
        link.split("?", 1)[1].split("#", 1)[0]
        if "?" in link else ""
    )

    real = p.get("security") == "reality"
    fp = (p.get("fp") or ("chrome" if real else "")).lower()

    return _FP_PRIORITY.get(fp, 10) if fp else 100


def base_signature(link):
    body = link.split("#", 1)[0].strip()

    if link.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(body[8:]))

            return (
                f"vmess://{obj.get('add')}:{obj.get('port')}:"
                f"{obj.get('id')}"
            )
        except Exception:
            return body

    if "?" in body:
        path, _, query = body.partition("?")
        p = parse_params(query)

        if p.get("security") == "reality" and p.get("pbk"):
            _, _, hp = path.partition("://")

            uuid = ""
            if "@" in hp:
                uuid, _, hp = hp.rpartition("@")

            try:
                _, port = split_host_port(hp)
            except Exception:
                port = 0

            return (
                f"reality://{uuid}@{port}?"
                f"pbk={p.get('pbk')}&sid={p.get('sid', '')}"
                f"&sni={p.get('sni', '')}&flow={p.get('flow', '')}"
                f"&net={p.get('type', 'tcp')}"
            )

        clean = "&".join(
            f"{k}={v}" for k, v in sorted(p.items()) if k != "fp"
        )

        return f"{path}?{clean}" if clean else path

    return body


def deduplicate_by_fp_priority(items):
    best = {}
    order = []

    for item in items:
        sig = base_signature(item["raw"])
        pri = fp_priority(item["raw"])

        if sig not in best:
            best[sig] = (pri, item)
            order.append(sig)

        elif pri < best[sig][0]:
            best[sig] = (pri, item)

    return [best[sig][1] for sig in order]


# ============================================================
# SUBSCRIPTION DOWNLOAD
# ============================================================

def fetch_url(url, timeout=25):
    req = urllib.request.Request(
        url, headers={"User-Agent": "v2rayN/6.23"}
    )

    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read().decode("utf-8", "ignore")


def content_to_links(content):
    if not re.search(r"(vless|vmess|trojan)://", content):
        try:
            decoded = b64_decode("".join(content.split()))

            if re.search(r"(vless|vmess|trojan)://", decoded):
                content = decoded
        except Exception:
            pass

    return [
        line.strip()
        for line in re.split(r"\r?\n", content)
        if line.strip().startswith(SCHEMES)
    ]


def collect_items(urls, require_fp=False):
    contents = {}

    def grab(url):
        error = None

        for attempt in range(2):
            try:
                return url, fetch_url(url), None
            except Exception as exc:
                error = exc
                time.sleep(1)

        return url, None, error

    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(grab, url) for url in urls]

        for future in as_completed(futures):
            url, content, error = future.result()

            if error is None:
                contents[url] = content
            else:
                tprint(f"[!] Download failed: {url} ({error})")

    seen = set()
    items = []
    stats = []

    for url in urls:
        if url not in contents:
            continue

        links = content_to_links(contents[url])

        st = {
            "url": url,
            "fetched": len(links),
            "unique": 0,
            "alive": 0,
            "gemini": 0,
            "no_fp": 0
        }

        stats.append(st)

        for raw in links:
            sig = dedup_signature(raw)

            if sig in seen:
                continue

            seen.add(sig)

            if require_fp and not link_has_fp(raw):
                st["no_fp"] += 1
                continue

            items.append({
                "raw": raw,
                "sub": url,
                "name": link_remark(raw, f"node_{len(items)+1}")
            })

            st["unique"] += 1

    before = len(items)
    items = deduplicate_by_fp_priority(items)

    if before > len(items):
        tprint(
            f"[i] Fingerprint dedup removed {before-len(items)} configs"
        )

    return items, stats


def load_local_configs(path, require_fp=False):
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    links = content_to_links(content)
    label = f"local:{os.path.basename(path)}"

    seen = set()
    items = []
    no_fp = 0

    for raw in links:
        sig = dedup_signature(raw)

        if sig in seen:
            continue

        seen.add(sig)

        if require_fp and not link_has_fp(raw):
            no_fp += 1
            continue

        items.append({
            "raw": raw,
            "sub": label,
            "name": link_remark(raw, f"node_{len(items)+1}")
        })

    items = deduplicate_by_fp_priority(items)

    return items, [{
        "url": label,
        "fetched": len(links),
        "unique": len(items),
        "alive": 0,
        "gemini": 0,
        "no_fp": no_fp
    }]


# ============================================================
# PROCESS AND PORT READINESS
# ============================================================

def wait_for_port(port, timeout=4):
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        try:
            with socket.create_connection(
                ("127.0.0.1", port), timeout=0.3
            ):
                return True
        except OSError:
            time.sleep(0.1)

    return False


def start_xray(xray_path, cfg_path, port):
    proc = subprocess.Popen(
        [xray_path, "run", "-c", cfg_path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if not wait_for_port(port):
        proc.kill()

        try:
            proc.wait(timeout=2)
        except Exception:
            pass

        raise RuntimeError("XRAY_PORT_NOT_READY")

    return proc


# ============================================================
# CURL HELPERS
# ============================================================

def curl_run(args, timeout):
    try:
        result = subprocess.run(
            [CURL] + args,
            capture_output=True,
            timeout=timeout + 4
        )

        return (
            result.returncode,
            result.stdout.decode("utf-8", "ignore")
        )

    except Exception:
        return 1, ""


# ============================================================
# MULTI-SAMPLE LATENCY ENGINE
# ============================================================

def percentile(values, percentile_value):
    if not values:
        return 0.0

    ordered = sorted(values)

    if len(ordered) == 1:
        return float(ordered[0])

    position = (len(ordered) - 1) * percentile_value / 100
    lower = math.floor(position)
    upper = math.ceil(position)

    if lower == upper:
        return float(ordered[lower])

    fraction = position - lower

    return (
        ordered[lower] * (1 - fraction) +
        ordered[upper] * fraction
    )


def measure_latency(port, cfg):
    samples = []

    count = cfg["ping_samples"]
    minimum = cfg["ping_min_success"]

    for index in range(count):
        start = time.monotonic()

        rc, output = curl_run([
            "-s",
            "-m", str(cfg["ping_sample_timeout_s"]),
            "--socks5-hostname", f"127.0.0.1:{port}",
            "-o", "NUL" if os.name == "nt" else "/dev/null",
            "-w", "%{time_total}",
            "https://www.cloudflare.com/cdn-cgi/trace"
        ], cfg["ping_sample_timeout_s"])

        if rc == 0:
            try:
                elapsed = float(output.strip()) * 1000

                if elapsed > 0:
                    samples.append(elapsed)

            except ValueError:
                pass

        if index < count - 1:
            time.sleep(cfg["ping_interval_s"])

    success_rate = len(samples) / max(count, 1) * 100

    if len(samples) < minimum:
        return {
            "samples": samples,
            "success_rate": success_rate,
            "median": 0,
            "p95": 0,
            "jitter": 0,
            "passed": False
        }

    median = statistics.median(samples)
    p95 = percentile(samples, 95)

    # Mean absolute difference between consecutive samples.
    if len(samples) >= 2:
        jitter = statistics.mean(
            abs(samples[i] - samples[i-1])
            for i in range(1, len(samples))
        )
    else:
        jitter = 0

    passed = p95 <= cfg["ping_p95_max_ms"]

    return {
        "samples": samples,
        "success_rate": success_rate,
        "median": round(median, 2),
        "p95": round(p95, 2),
        "jitter": round(jitter, 2),
        "passed": passed
    }


# ============================================================
# QUALITY BATTERY
# ============================================================

def quality_battery(port, q, workdir):
    socks = [
        "--socks5-hostname",
        f"127.0.0.1:{port}"
    ]

    devnull = "NUL" if os.name == "nt" else "/dev/null"

    # 1. Keep-alive

    n = q["ka_requests"]

    rc, output = curl_run([
        "-s",
        "-m", str(q["ka_req_timeout"]),
        *socks,
        "-o", devnull,
        "-w", "%{time_total}\n",
        *(
            ["https://speed.cloudflare.com/__down?bytes=1"]
            * n
        )
    ], n * q["ka_req_timeout"] + 4)

    try:
        times = [float(x) for x in output.split()]
    except ValueError:
        times = []

    if rc != 0 or len(times) != n:
        return False, "ka"

    spread = max(times) / max(min(times), 0.001)

    if spread > q["ka_spread"]:
        return False, "jitter"

    # 2. Download

    want = q["dl_bytes"]

    rc, output = curl_run([
        "-s",
        "-m", str(q["dl_max"]),
        *socks,
        "-o", devnull,
        "-w", "%{size_download}",
        "--speed-limit", str(q["dl_min_bps"]),
        "--speed-time", str(q["dl_stall"]),
        f"https://speed.cloudflare.com/__down?bytes={want}"
    ], q["dl_max"])

    try:
        received = int(output.strip() or 0)
    except ValueError:
        received = 0

    if rc != 0 or received < want * 0.98:
        return False, "dl"

    # 3. Upload

    upload_file = os.path.join(workdir, f"up_{port}.bin")

    try:
        if (
            not os.path.isfile(upload_file) or
            os.path.getsize(upload_file) != q["up_bytes"]
        ):
            with open(upload_file, "wb") as f:
                f.write(os.urandom(q["up_bytes"]))

    except OSError:
        return False, "up"

    rc, output = curl_run([
        "-s",
        "-m", str(q["up_max"]),
        *socks,
        "-o", devnull,
        "-w", "%{http_code}",
        "--data-binary", f"@{upload_file}",
        "-H", "Content-Type: application/octet-stream",
        "https://speed.cloudflare.com/__up"
    ], q["up_max"])

    if rc != 0 or output.strip() != "200":
        return False, "up"

    return True, ""


# ============================================================
# QUALITY SCORING
# ============================================================

def calculate_quality_score(result):
    """
    Score: 0-100

    Latency:      35 points
    P95:          20 points
    Jitter:       20 points
    Success rate: 15 points
    Quality test: 10 points

    This is a relative engineering score, not a measured
    guarantee of real-world application performance.
    """

    median = result.get("median", 0)
    p95 = result.get("p95", 0)
    jitter = result.get("jitter", 0)
    success = result.get("success_rate", 0)

    latency_score = max(0, 35 * (1 - median / 5000))
    p95_score = max(0, 20 * (1 - p95 / 8000))
    jitter_score = max(0, 20 * (1 - jitter / 2000))
    success_score = 15 * success / 100

    quality_score = 10 if result.get("quality_ok") else 0

    score = (
        latency_score +
        p95_score +
        jitter_score +
        success_score +
        quality_score
    )

    return round(max(0, min(100, score)), 2)


# ============================================================
# GEMINI DEEP CHECK
# ============================================================

def gemini_check(port, cfg):
    socks = [
        "--socks5-hostname",
        f"127.0.0.1:{port}"
    ]

    last_status = "GEMINI_BLOCKED"
    last_google_loc = ""

    for attempt in range(cfg["gemini_retry"] + 1):
        command = [
            "-s",
            "-i",
            "-m", str(cfg["gemini_timeout_s"]),
            "--max-redirs", "0",
            *socks,
            "-H",
            "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/130.0.0.0 Safari/537.36",
            "-H",
            "Accept-Language: en-US,en;q=0.9",
            "https://gemini.google.com/app"
        ]

        rc, output = curl_run(
            command, cfg["gemini_timeout_s"]
        )

        # Extract the last HTTP response header block.
        header_blocks = re.split(
            r"\r?\n\r?\n", output
        )

        header_text = ""
        body = ""

        for index, block in enumerate(header_blocks):
            if re.match(r"HTTP/\S+\s+\d+", block):
                header_text = block
                body = "\n\n".join(header_blocks[index+1:])
                break

        lines = header_text.splitlines()

        status_line = lines[0] if lines else ""

        code_match = re.search(
            r"HTTP/\S+\s+(\d+)", status_line
        )

        code = code_match.group(1) if code_match else ""

        location = ""

        for line in lines:
            if line.lower().startswith("location:"):
                location = line.partition(":")[2].strip().lower()
                break

        # Temporary HTTP failure -> retry
        if code in TRANSIENT_HTTP_CODES:
            last_status = f"HTTP_{code}"

            if attempt < cfg["gemini_retry"]:
                time.sleep(cfg["gemini_retry_delay_s"])
                continue

            return False, last_status, ""

        # Transport errors -> retry
        if rc != 0 and attempt < cfg["gemini_retry"]:
            time.sleep(cfg["gemini_retry_delay_s"])
            continue

        body_lower = body.lower()

        blocked = any(
            pattern in body_lower
            for pattern in BLOCKED_PATTERNS
        )

        # Extract Google detected country
        match = re.search(
            r'["\']vXmutd["\']\s*:\s*["\']%\.@\.\\?["\']'
            r'([A-Z]{2})\\?["\']',
            body
        )

        google_loc = (
            match.group(1).upper()
            if match else ""
        )

        last_google_loc = google_loc

        geo_ok = True

        if google_loc:
            if (
                google_loc in UNSUPPORTED_GEMINI_COUNTRIES or
                google_loc not in cfg["allowed_countries"]
            ):
                geo_ok = False

        passed = False

        if rc == 0 and geo_ok and not blocked:
            if code == "200" and len(body) > MIN_GEMINI_HTML_LEN:
                passed = True

            elif code in ("301", "302", "303", "307"):
                valid_domains = (
                    "gemini.google.com",
                    "accounts.google.com",
                    "consent.google.com",
                    "google.com"
                )

                if (
                    "support.google.com" not in location and
                    any(domain in location for domain in valid_domains)
                ):
                    passed = True

        if passed:
            return True, "PASS_GEMINI", google_loc

        return False, "GEMINI_BLOCKED", google_loc

    return False, last_status, last_google_loc


# ============================================================
# SINGLE NODE TEST
# ============================================================

def test_config(xray_path, item, cfg, workdir):
    idx = worker_index()

    port = cfg["base_port"] + idx
    cfg_path = os.path.join(
        workdir, f"xray_w{idx}.json"
    )

    outbound = link_outbound(item["raw"])

    result = {
        **item,
        "alive": False,
        "status": "DEAD",
        "loc": "",
        "ip": "",
        "ping": 0,
        "median": 0,
        "p95": 0,
        "jitter": 0,
        "success_rate": 0,
        "samples": [],
        "gemini": False,
        "google_loc": "",
        "quality_ok": True,
        "q_fail": "",
        "quality_score": 0
    }

    if outbound is None:
        result["status"] = "UNSUPPORTED"
        return result

    xray_config = {
        "log": {"loglevel": "none"},
        "inbounds": [{
            "port": port,
            "listen": "127.0.0.1",
            "protocol": "socks",
            "settings": {
                "auth": "noauth",
                "udp": True
            }
        }],
        "outbounds": [
            outbound,
            {"protocol": "freedom", "tag": "direct"}
        ]
    }

    proc = None

    try:
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(xray_config, f)

        proc = start_xray(
            xray_path, cfg_path, port
        )

        # Multi-sample latency
        latency = measure_latency(port, cfg)

        result.update({
            "samples": latency["samples"],
            "success_rate": latency["success_rate"],
            "median": latency["median"],
            "p95": latency["p95"],
            "jitter": latency["jitter"],
            "ping": latency["median"]
        })

        if not latency["passed"]:
            result["status"] = "UNSTABLE"

            if len(latency["samples"]) < cfg["ping_min_success"]:
                result["status"] = "PING_FAILURE"

            return result

        # Location and egress IP
        rc, trace = curl_run([
            "-s",
            "-m", "8",
            "--socks5-hostname", f"127.0.0.1:{port}",
            "https://www.cloudflare.com/cdn-cgi/trace"
        ], 8)

        if rc != 0:
            result["status"] = "TRACE_FAILURE"
            return result

        loc = re.search(
            r"^loc=([A-Z]{2})$", trace, re.M
        )

        ip_match = re.search(
            r"^ip=(\S+)$", trace, re.M
        )

        if not loc:
            result["status"] = "TRACE_FAILURE"
            return result

        country = loc.group(1)

        result.update({
            "alive": True,
            "loc": country,
            "ip": ip_match.group(1) if ip_match else ""
        })

        # Iran exception
        if country == "IR":
            result["status"] = "PASS_IRAN"

            if cfg["quality"]["enabled"]:
                q_ok, reason = quality_battery(
                    port, cfg["quality"], workdir
                )

                result["quality_ok"] = q_ok
                result["q_fail"] = reason

                if not q_ok:
                    result["status"] = "IRAN_QFAIL"

            result["quality_score"] = calculate_quality_score(
                result
            )

            return result

        if country not in cfg["allowed_countries"]:
            result["status"] = "OTHER_COUNTRY"
            return result

        # Gemini
        gemini_ok, status, google_loc = gemini_check(
            port, {
                **cfg,
                "allowed_countries": cfg["allowed_countries"]
            }
        )

        result["gemini"] = gemini_ok
        result["google_loc"] = google_loc
        result["status"] = status

        # Quality battery
        if cfg["quality"]["enabled"]:
            q_ok, reason = quality_battery(
                port, cfg["quality"], workdir
            )

            result["quality_ok"] = q_ok
            result["q_fail"] = reason

            if not q_ok and gemini_ok:
                result["status"] = "GEMINI_QFAIL"

        result["quality_score"] = calculate_quality_score(
            result
        )

        return result

    except Exception as exc:
        result["status"] = (
            "XRAY_START_FAILURE"
            if "XRAY_PORT_NOT_READY" in str(exc)
            else "ERROR"
        )

        return result

    finally:
        if proc is not None:
            proc.kill()

            try:
                proc.wait(timeout=3)
            except Exception:
                pass

        try:
            os.remove(cfg_path)
        except OSError:
            pass


# ============================================================
# GREYNOISE
# ============================================================

def extract_candidate_ips(result):
    ips = set()

    egress = result.get("ip", "")

    if egress and re.match(
        r"^\d+\.\d+\.\d+\.\d+$", egress
    ):
        ips.add(egress)

    match = re.search(
        r"@([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+):",
        result.get("raw", "")
    )

    if match:
        ips.add(match.group(1))

    return ips


def query_greynoise(ip, timeout=4):
    url = f"https://api.greynoise.io/v3/community/{ip}"

    req = urllib.request.Request(
        url,
        headers={"User-Agent": "curl/8.2.1"}
    )

    try:
        with urllib.request.urlopen(
            req, timeout=timeout
        ) as response:
            data = json.loads(
                response.read().decode()
            )

            return data.get(
                "classification", "unknown"
            ).lower()

    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "clean"

        return "error"

    except Exception:
        return "error"


def filter_greynoise(candidates, blocked, workers=5):
    if not candidates or not blocked:
        return list(candidates), []

    node_ips = {
        id(item): extract_candidate_ips(item)
        for item in candidates
    }

    unique_ips = sorted(
        set().union(*node_ips.values())
    )

    classifications = {}

    if unique_ips:
        with ThreadPoolExecutor(
            max_workers=min(workers, len(unique_ips))
        ) as pool:

            futures = {
                pool.submit(query_greynoise, ip): ip
                for ip in unique_ips
            }

            for future in as_completed(futures):
                ip = futures[future]

                try:
                    classifications[ip] = future.result()
                except Exception:
                    classifications[ip] = "error"

    kept = []
    excluded = []

    for item in candidates:
        bad = None

        for ip in node_ips[id(item)]:
            cls = classifications.get(ip, "clean")

            if cls in blocked:
                bad = (cls, ip)
                break

        if bad:
            item["greynoise_class"] = bad[0]
            item["greynoise_ip"] = bad[1]
            excluded.append(item)
        else:
            kept.append(item)

    return kept, excluded


# ============================================================
# RANKING
# ============================================================

def rank_results(results):
    """
    Gemini nodes are ranked by:
    1. Quality score
    2. Median latency
    3. P95
    4. Jitter

    This prevents a single low ping from dominating ranking.
    """

    return sorted(
        results,
        key=lambda r: (
            -r.get("quality_score", 0),
            r.get("median", float("inf")),
            r.get("p95", float("inf")),
            r.get("jitter", float("inf"))
        )
    )


# ============================================================
# REPORT
# ============================================================

def sub_short_name(url):
    match = re.search(
        r"github(?:usercontent)?\.com/([^/]+)/", url
    )

    owner = match.group(1) + "/" if match else ""

    tail = [
        part for part in url.rstrip("/").split("/")
        if part
    ]

    return (owner + (tail[-1] if tail else ""))[:42]


def write_report(
    path, sub_stats, summary, gemini_nodes, started, prefix
):
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    run_id = os.environ.get("GITHUB_RUN_ID", "")

    run_link = (
        f"https://github.com/{repo}/actions/runs/{run_id}"
        if repo and run_id else "Local run"
    )

    lines = [
        "# Github-Gemini — Build Report",
        "",
        f"- **Run:** {run_link}",
        f"- **Date UTC:** {time.strftime('%Y-%m-%d %H:%M')}",
        f"- **Duration:** {int((time.time()-started)/60)} min",
        "",
        "## Funnel",
        "",
        f"- Tested: {summary['tested']}",
        f"- Alive: {summary['alive']}",
        f"- Gemini OK: {summary['raw_gemini']}",
        f"- Quality rejects: {summary['quality_rejects']}",
        f"- GreyNoise excluded: {summary['gn_excluded']}",
        f"- Final subscription: {summary['in_sub']}",
        "",
        "## Latency and stability",
        "",
        f"- Median ping: {summary['median_ping']} ms",
        f"- Median P95: {summary['median_p95']} ms",
        f"- Median jitter: {summary['median_jitter']} ms",
        "",
        "## Gemini nodes ranking",
        "",
        "| Rank | Country | Score | Median | P95 | Jitter | Success |",
        "|---:|---|---:|---:|---:|---:|---:|"
    ]

    for index, node in enumerate(gemini_nodes, 1):
        lines.append(
            f"| {index} | {node['loc']} | "
            f"{node['quality_score']} | "
            f"{node['median']} | {node['p95']} | "
            f"{node['jitter']} | "
            f"{node['success_rate']:.0f}% |"
        )

    lines += [
        "",
        "## Per-subscription statistics",
        "",
        "| Subscription | Fetched | Unique | Alive | Gemini |",
        "|---|---:|---:|---:|---:|"
    ]

    for st in sub_stats:
        lines.append(
            f"| {sub_short_name(st['url'])} | "
            f"{st['fetched']} | {st['unique']} | "
            f"{st['alive']} | {st['gemini']} |"
        )

    lines += [
        "",
        "## Status",
        "",
        "Quality score is an engineering ranking metric, "
        "not a guarantee of application performance.",
        ""
    ]

    if repo:
        lines.append(
            f"Subscription: https://raw.githubusercontent.com/"
            f"{repo}/main/{prefix}.txt"
        )

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


# ============================================================
# MAIN
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description="Github-Gemini Subscription Builder v2"
    )

    parser.add_argument("--settings", default="settings.json")
    parser.add_argument("--configs-file")
    parser.add_argument("--out-prefix", default="Github-Gemini")
    parser.add_argument("--xray")
    parser.add_argument("--workers", type=int)
    parser.add_argument("--max-configs", type=int)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()

    settings = load_settings(args.settings)
    cfg = get_settings(settings, args)

    cfg["allowed_countries"] = set(
        settings.get("allowed_countries", list(DEFAULT_ALLOWED))
    )

    started = time.time()

    print("=" * 75)
    print("       GITHUB-GEMINI SUBSCRIPTION BUILDER v2")
    print("=" * 75)

    print(
        f"Workers={cfg['workers']} | "
        f"Samples={cfg['ping_samples']} | "
        f"Minimum successful={cfg['ping_min_success']} | "
        f"P95 limit={cfg['ping_p95_max_ms']}ms"
    )

    print(
        f"Runtime budget={cfg['runtime_budget_min']} minutes"
    )

    # --------------------------------------------------------
    # 1. Collect
    # --------------------------------------------------------

    if args.configs_file:
        items, sub_stats = load_local_configs(
            args.configs_file,
            cfg["require_fingerprint"]
        )

    else:
        urls = settings.get("subscription_urls", [])

        if not urls:
            print("[!] No subscription URLs found.")
            sys.exit(2)

        print(f"[*] Downloading {len(urls)} subscriptions...")

        items, sub_stats = collect_items(
            urls,
            cfg["require_fingerprint"]
        )

    total_no_fp = sum(
        st.get("no_fp", 0) for st in sub_stats
    )

    total_unique = len(items)

    if total_unique > cfg["max_configs"]:
        items = items[:cfg["max_configs"]]

    print(
        f"[+] Unique configs: {total_unique}"
        + (
            f" | excluded no-fingerprint: {total_no_fp}"
            if total_no_fp else ""
        )
    )

    if args.dry_run:
        parseable = sum(
            1 for item in items
            if link_outbound(item["raw"]) is not None
        )

        print(
            f"[DRY RUN] Parseable: {parseable}/{len(items)}"
        )

        sys.exit(0)

    # --------------------------------------------------------
    # 2. Xray
    # --------------------------------------------------------

    xray_path = find_xray(args.xray)

    if not xray_path:
        print("[!] Xray binary not found.")
        sys.exit(2)

    print(f"[+] Xray: {xray_path}")

    workdir = os.path.join(
        os.environ.get(
            "RUNNER_TEMP",
            os.environ.get("TEMP", "/tmp")
        ),
        "gemini_tester"
    )

    os.makedirs(workdir, exist_ok=True)

    # --------------------------------------------------------
    # 3. Bounded parallel testing
    # --------------------------------------------------------

    print(
        f"[*] Testing {len(items)} configs "
        f"with {cfg['workers']} workers..."
    )

    results = []

    deadline = (
        started +
        cfg["runtime_budget_min"] * 60
    )

    done = 0
    cancelled = 0

    # Bounded submission:
    # Never submit the entire 20,000-node list at once.
    iterator = iter(items)

    with ThreadPoolExecutor(
        max_workers=cfg["workers"]
    ) as pool:

        pending = {}

        def submit_next():
            if time.monotonic() >= deadline:
                return False

            try:
                item = next(iterator)
            except StopIteration:
                return False

            future = pool.submit(
                test_config,
                xray_path,
                item,
                cfg,
                workdir
            )

            pending[future] = item

            return True

        for _ in range(min(cfg["workers"], len(items))):
            if not submit_next():
                break

        while pending:
            remaining = deadline - time.monotonic()

            if remaining <= 0:
                print("[!] Runtime budget reached.")

                for future in pending:
                    if future.cancel():
                        cancelled += 1

                break

            completed, _ = concurrent.futures.wait(
                pending,
                timeout=min(remaining, 1),
                return_when=concurrent.futures.FIRST_COMPLETED
            )

            for future in completed:
                pending.pop(future)

                try:
                    result = future.result()
                except Exception:
                    result = {
                        **{},
                        "alive": False,
                        "gemini": False,
                        "quality_ok": False,
                        "status": "ERROR",
                        "quality_score": 0,
                        "q_fail": ""
                    }

                results.append(result)
                done += 1

                status = result.get("status", "ERROR")
                name = result.get("name", "unknown")[:35]

                if status == "PASS_GEMINI":
                    tprint(
                        f"[{done}] PASS {result['loc']} "
                        f"score={result['quality_score']:.1f} "
                        f"median={result['median']:.0f}ms "
                        f"P95={result['p95']:.0f}ms "
                        f"jitter={result['jitter']:.0f}ms "
                        f"{name}"
                    )

                elif status == "PASS_IRAN":
                    tprint(
                        f"[{done}] IRAN "
                        f"median={result['median']:.0f}ms "
                        f"score={result['quality_score']:.1f} "
                        f"{name}"
                    )

                else:
                    tprint(
                        f"[{done}] {status:<20} {name}"
                    )

                submit_next()

            if not completed:
                continue

        if pending:
            print(
                f"[!] {len(pending)} unfinished tasks. "
                f"Cancelled before execution: {cancelled}."
            )

    # --------------------------------------------------------
    # 4. Categorize results
    # --------------------------------------------------------

    gemini_ok = [
        r for r in results
        if r.get("gemini") and
        r.get("quality_ok") and
        r.get("status") == "PASS_GEMINI"
    ]

    iran_ok = [
        r for r in results
        if r.get("loc") == "IR" and
        r.get("alive") and
        r.get("quality_ok") and
        r.get("status") == "PASS_IRAN"
    ]

    alive_only = [
        r for r in results
        if r.get("alive") and
        not r.get("gemini") and
        r.get("loc") in cfg["allowed_countries"] and
        r.get("loc") != "IR" and
        r.get("quality_ok")
    ]

    gemini_ok = rank_results(gemini_ok)
    iran_ok = rank_results(iran_ok)
    alive_only = rank_results(alive_only)

    # --------------------------------------------------------
    # 5. GreyNoise
    # --------------------------------------------------------

    gn_excluded = []

    if cfg["greynoise_filter"]:
        candidates = (
            gemini_ok +
            iran_ok +
            (
                alive_only
                if cfg["include_alive_no_gemini"]
                else []
            )
        )

        if candidates:
            print(
                f"[*] GreyNoise checking "
                f"{len(candidates)} candidates..."
            )

            kept, gn_excluded = filter_greynoise(
                candidates,
                cfg["greynoise_block_classifications"]
            )

            excluded_ids = {
                id(item) for item in gn_excluded
            }

            gemini_ok = [
                r for r in gemini_ok
                if id(r) not in excluded_ids
            ]

            iran_ok = [
                r for r in iran_ok
                if id(r) not in excluded_ids
            ]

            alive_only = [
                r for r in alive_only
                if id(r) not in excluded_ids
            ]

    # --------------------------------------------------------
    # 6. Final subscription
    # --------------------------------------------------------

    final_links = []

    for result in gemini_ok:
        name = (
            build_prefix(result["loc"], True) +
            strip_old_prefix(result["name"])
        )

        final_links.append(
            rename_link(result["raw"], name)
        )

    # Iran nodes are always included independently of
    # include_alive_no_gemini.
    for result in iran_ok:
        name = (
            build_prefix("IR", False) +
            strip_old_prefix(result["name"])
        )

        final_links.append(
            rename_link(result["raw"], name)
        )

    if cfg["include_alive_no_gemini"]:
        for result in alive_only:
            name = (
                build_prefix(result["loc"], False) +
                strip_old_prefix(result["name"])
            )

            final_links.append(
                rename_link(result["raw"], name)
            )

    # --------------------------------------------------------
    # 7. Statistics
    # --------------------------------------------------------

    by_sub = {
        st["url"]: st for st in sub_stats
    }

    for result in results:
        st = by_sub.get(result.get("sub"))

        if not st:
            continue

        if result.get("alive"):
            st["alive"] += 1

        if result.get("gemini"):
            st["gemini"] += 1

    alive_count = sum(
        1 for r in results if r.get("alive")
    )

    raw_gemini = sum(
        1 for r in results if r.get("gemini")
    )

    quality_rejects = sum(
        1 for r in results
        if r.get("alive") and not r.get("quality_ok")
    )

    valid_latency = [
        r for r in results
        if r.get("median", 0) > 0
    ]

    summary = {
        "tested": len(results),
        "alive": alive_count,
        "raw_gemini": raw_gemini,
        "quality_rejects": quality_rejects,
        "gn_excluded": len(gn_excluded),
        "in_sub": len(final_links),
        "median_ping": round(
            statistics.median(
                [r["median"] for r in valid_latency]
            ), 2
        ) if valid_latency else 0,
        "median_p95": round(
            statistics.median(
                [r["p95"] for r in valid_latency]
            ), 2
        ) if valid_latency else 0,
        "median_jitter": round(
            statistics.median(
                [r["jitter"] for r in valid_latency]
            ), 2
        ) if valid_latency else 0
    }

    # --------------------------------------------------------
    # 8. Console report
    # --------------------------------------------------------

    print()
    print("=" * 75)
    print("FINAL REPORT")
    print("=" * 75)

    print(f"Tested: {summary['tested']}")
    print(f"Alive: {summary['alive']}")
    print(f"Gemini OK: {summary['raw_gemini']}")
    print(f"Quality rejects: {quality_rejects}")
    print(f"GreyNoise excluded: {len(gn_excluded)}")

    print(
        f"Median ping: {summary['median_ping']} ms"
    )

    print(
        f"Median P95: {summary['median_p95']} ms"
    )

    print(
        f"Median jitter: {summary['median_jitter']} ms"
    )

    print()
    print(
        f"FINAL SUBSCRIPTION: {len(final_links)}"
    )

    print(
        f"Gemini: {len(gemini_ok)} | "
        f"Iran: {len(iran_ok)} | "
        f"Alive-only: {len(alive_only) if cfg['include_alive_no_gemini'] else 0}"
    )

    print()
    print("TOP GEMINI NODES")
    print("-" * 75)

    for index, result in enumerate(gemini_ok[:20], 1):
        print(
            f"{index:>2}. {result['loc']} "
            f"Score={result['quality_score']:>5} "
            f"Median={result['median']:>7} "
            f"P95={result['p95']:>7} "
            f"Jitter={result['jitter']:>7} "
            f"{result['name'][:25]}"
        )

    # --------------------------------------------------------
    # 9. Output
    # --------------------------------------------------------

    if not final_links:
        print(
            "[!] Zero configs passed. "
            "Previous subscription was not overwritten."
        )

        sys.exit(3)

    plain_file = os.path.abspath(
        f"{args.out_prefix}-plain.txt"
    )

    b64_file = os.path.abspath(
        f"{args.out_prefix}.txt"
    )

    with open(
        plain_file, "w", encoding="utf-8", newline="\n"
    ) as f:
        f.write("\n".join(final_links) + "\n")

    blob = base64.b64encode(
        "\n".join(final_links).encode("utf-8")
    ).decode()

    with open(
        b64_file, "w", encoding="utf-8", newline="\n"
    ) as f:
        f.write(blob + "\n")

    report_path = os.path.abspath("REPORT.md")

    write_report(
        report_path,
        sub_stats,
        summary,
        gemini_ok,
        started,
        args.out_prefix
    )

    print()
    print("[+] Output files written:")
    print(f"    {b64_file}")
    print(f"    {plain_file}")
    print(f"    {report_path}")

    repo = os.environ.get("GITHUB_REPOSITORY")

    if repo:
        print(
            f"Subscription: https://raw.githubusercontent.com/"
            f"{repo}/main/{args.out_prefix}.txt"
        )

        print(
            f"jsDelivr: https://cdn.jsdelivr.net/gh/"
            f"{repo}@main/{args.out_prefix}.txt"
        )

    print()
    print(
        f"Total runtime: "
        f"{(time.time()-started)/60:.1f} minutes"
    )


if __name__ == "__main__":
    main()
