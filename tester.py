#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Github-Gemini Subscription Builder
Version: 2.1 - Stability & Quality Engine

Pipeline:
Download -> Parse -> Deduplicate -> Xray readiness
-> Multi-sample latency -> Stability analysis
-> Cloudflare trace dominant Country/IP
-> Gemini deep check with selective retry -> Quality battery
-> GreyNoise -> Quality ranking -> Subscription output

Python stdlib only.
"""

import argparse
import base64
import concurrent.futures
import json
import os
import re
import shutil
import socket
import statistics
import subprocess
import sys
import threading
import time
import urllib.error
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

TRACE_TIME_MARKER = "\n__CF_TIME_TOTAL__:"

DEFAULT_ALLOWED = {
    "US", "CA", "DE", "FR", "NL", "GB", "CH", "NO",
    "TR", "AE", "SG", "AU", "NZ", "FI", "SE", "IE", "BE",
}

UNSUPPORTED_GEMINI_COUNTRIES = {
    "RU", "IR", "CN", "KP", "CU", "SY", "BY",
}

VALID_GEMINI_REDIRECT_DOMAINS = (
    "gemini.google.com",
    "accounts.google.com",
    "consent.google.com",
    "google.com",
)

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
REDIRECT_HTTP_CODES = {"301", "302", "303", "307", "308"}

MIN_GEMINI_HTML_LEN = 2500

XRAY_CANDIDATES_WIN = [
    r"C:\Program Files\FlyFrogLLC\Happ\core\xray.exe",
    r"C:\v2rayN\bin\Xray\xray.exe",
    r"C:\v2rayN\xray\xray.exe",
]

# ============================================================
# GLOBAL STATE & THREADING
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
    if not path or not os.path.isfile(path):
        return {}

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _pick_setting(settings, keys, default):
    for key in keys:
        if key in settings and settings[key] is not None:
            return settings[key]
    return default


def get_settings(settings, args=None):
    settings = settings or {}

    arg_workers = getattr(args, "workers", None) if args is not None else None
    arg_max_configs = (
        getattr(args, "max_configs", None) if args is not None else None
    )

    latency_samples = max(
        1,
        int(_pick_setting(settings, ("latency_samples", "ping_samples"), 5)),
    )
    latency_min_success = max(
        1,
        int(
            _pick_setting(
                settings, ("latency_min_success", "ping_min_success"), 3
            )
        ),
    )
    latency_timeout_s = float(
        _pick_setting(
            settings, ("latency_timeout_s", "ping_sample_timeout_s"), 5.0
        )
    )
    latency_interval_s = max(
        0.0,
        float(
            _pick_setting(
                settings, ("latency_interval_s", "ping_interval_s"), 0.25
            )
        ),
    )
    latency_max_p95_ms = float(
        _pick_setting(
            settings, ("latency_max_p95_ms", "ping_p95_max_ms"), 8000.0
        )
    )

    gemini_retries = max(
        0,
        int(_pick_setting(settings, ("gemini_retries", "gemini_retry"), 1)),
    )
    gemini_retry_delay_s = max(
        0.0,
        float(_pick_setting(settings, ("gemini_retry_delay_s",), 1.0)),
    )

    allowed_countries = {
        str(c).upper()
        for c in settings.get("allowed_countries", list(DEFAULT_ALLOWED))
    }

    return {
        "workers": max(
            1, int(arg_workers or settings.get("workers", 16))
        ),
        "max_latency_ms": float(settings.get("max_latency_ms", 5000)),
        "gemini_timeout_s": float(settings.get("gemini_timeout_s", 6)),
        "base_port": int(settings.get("base_port", 28100)),
        "max_configs": max(
            1, int(arg_max_configs or settings.get("max_configs", 20000))
        ),
        "runtime_budget_min": float(settings.get("runtime_budget_min", 90)),
        "xray_ready_timeout_s": float(
            settings.get("xray_ready_timeout_s", 4.0)
        ),
        "include_alive_no_gemini": bool(
            settings.get("include_alive_no_gemini", False)
        ),
        "require_fingerprint": bool(
            settings.get("require_fingerprint", True)
        ),
        "greynoise_filter": bool(settings.get("greynoise_filter", True)),
        "greynoise_block_classifications": {
            str(x).lower()
            for x in settings.get(
                "greynoise_block_classifications",
                ["suspicious", "malicious"],
            )
        },
        "allowed_countries": allowed_countries,

        # Multi-sample latency (canonical keys)
        "latency_samples": latency_samples,
        "latency_min_success": latency_min_success,
        "latency_timeout_s": latency_timeout_s,
        "latency_interval_s": latency_interval_s,
        "latency_max_p95_ms": latency_max_p95_ms,

        # Gemini retry (canonical keys)
        "gemini_retries": gemini_retries,
        "gemini_retry_delay_s": gemini_retry_delay_s,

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
        },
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
            chr(0x1F1E6 + ord(country[0]) - 65)
            + chr(0x1F1E6 + ord(country[1]) - 65)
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
        for k, _, v in (part.partition("=") for part in query.split("&"))
        if k
    }


def find_xray(explicit=None):
    if explicit:
        return explicit if os.path.isfile(explicit) else None

    for path in XRAY_CANDIDATES_WIN:
        if os.path.isfile(path):
            return path

    for path in ("./bin/xray", "./bin/xray.exe", "./xray", "./xray.exe"):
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
                "users": [user],
            }]
        },
        "streamSettings": {
            "network": net,
            "security": sec,
        },
    }

    ss = outbound["streamSettings"]

    if sec == "reality":
        ss["realitySettings"] = {
            "show": False,
            "fingerprint": fp or "chrome",
            "serverName": sni,
            "publicKey": p.get("pbk", ""),
            "shortId": p.get("sid", ""),
        }
    elif sec == "tls":
        tls = {
            "serverName": sni,
            "allowInsecure": True,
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
            "multiMode": False,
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
                    "security": "auto",
                }],
            }]
        },
        "streamSettings": {
            "network": net,
            "security": sec,
        },
    }

    ss = outbound["streamSettings"]

    if sec == "tls":
        tls = {
            "serverName": obj.get("sni") or obj.get("host") or addr,
            "allowInsecure": True,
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
            "multiMode": False,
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
        "allowInsecure": True,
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
                "password": urllib.parse.unquote(password),
            }]
        },
        "streamSettings": {
            "network": net,
            "security": "tls",
            "tlsSettings": tls,
        },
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
    "trojan://": parse_trojan,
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
# REMARKS, FINGERPRINT & DEDUPLICATION
# ============================================================

def link_remark(link, fallback):
    if "#" in link:
        name = urllib.parse.unquote(link.split("#", 1)[1]).strip()
        if name:
            return name

    if link.startswith("vmess://"):
        try:
            name = (
                json.loads(b64_decode(link[8:])).get("ps") or ""
            ).strip()
            if name:
                return name
        except Exception:
            pass

    return fallback


def strip_old_prefix(name):
    return re.sub(r"^[A-Z]{2}\S{0,6}-\s*", "", name).strip() or "node"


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
            fp = (obj.get("fp") or "").strip().lower()
            return (
                f"vmess://{obj.get('add')}:{obj.get('port')}:"
                f"{obj.get('id')}:fp={fp}"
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
    "randomized": 9,
}


def fp_priority(link):
    if link.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(link[8:].split("#", 1)[0]))
        except Exception:
            return (100, 1)

        real = obj.get("tls") == "reality"
        fp = (obj.get("fp") or ("chrome" if real else "")).lower()
        rank = _FP_PRIORITY.get(fp, 10) if fp else 100
        return (rank, 0 if real else 1)

    p = parse_params(
        link.split("?", 1)[1].split("#", 1)[0] if "?" in link else ""
    )

    real = p.get("security") == "reality"
    fp = (p.get("fp") or ("chrome" if real else "")).lower()
    rank = _FP_PRIORITY.get(fp, 10) if fp else 100
    return (rank, 0 if real else 1)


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


def collect_items(urls, require_fp=True):
    contents = {}

    def grab(url):
        error = None
        for _ in range(2):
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
            "no_fp": 0,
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
                "name": link_remark(raw, f"node_{len(items) + 1}"),
            })
            st["unique"] += 1

    before = len(items)
    items = deduplicate_by_fp_priority(items)

    if before > len(items):
        tprint(
            f"[i] Fingerprint dedup removed {before - len(items)} configs"
        )

    return items, stats


def load_local_configs(path, require_fp=True):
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
            "name": link_remark(raw, f"node_{len(items) + 1}"),
        })

    items = deduplicate_by_fp_priority(items)

    return items, [{
        "url": label,
        "fetched": len(links),
        "unique": len(items),
        "alive": 0,
        "gemini": 0,
        "no_fp": no_fp,
    }]


# ============================================================
# PROCESS & TCP PORT READINESS PROBE
# ============================================================

def wait_for_port(
    port, timeout=4.0, host="127.0.0.1", poll_interval=0.1, proc=None
):
    """
    Poll local TCP port until it accepts connections or timeout expires.
    Fails fast if the child process exits before the port becomes ready.
    """
    deadline = time.monotonic() + float(timeout)

    while time.monotonic() < deadline:
        if proc is not None and proc.poll() is not None:
            return False

        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break

        try:
            with socket.create_connection(
                (host, port), timeout=min(0.3, remaining)
            ):
                return True
        except OSError:
            sleep_for = min(
                poll_interval, max(0.0, deadline - time.monotonic())
            )
            if sleep_for > 0:
                time.sleep(sleep_for)

    return False


def start_xray(xray_path, cfg_path, port, timeout=4.0):
    proc = subprocess.Popen(
        [xray_path, "run", "-c", cfg_path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    if not wait_for_port(port, timeout=timeout, proc=proc):
        proc.kill()
        try:
            proc.wait(timeout=2)
        except Exception:
            pass
        raise RuntimeError("XRAY_PORT_NOT_READY")

    return proc


# ============================================================
# CURL & CLOUDFLARE TRACE HELPERS
# ============================================================

def curl_run(args, timeout):
    try:
        result = subprocess.run(
            [CURL] + args,
            capture_output=True,
            timeout=float(timeout) + 4.0,
        )
        return (
            result.returncode,
            result.stdout.decode("utf-8", "ignore"),
        )
    except subprocess.TimeoutExpired:
        return 28, ""
    except Exception:
        return 1, ""


def parse_cloudflare_trace(trace_text):
    if not trace_text:
        return "", ""

    loc_match = re.search(r"^loc=([A-Z]{2})\s*$", trace_text, re.M)
    ip_match = re.search(r"^ip=(\S+)\s*$", trace_text, re.M)

    country = loc_match.group(1).upper() if loc_match else ""
    ip = ip_match.group(1).strip() if ip_match else ""
    return country, ip


def resolve_dominant_country_ip(trace_records):
    """
    Determine country and IP by dominant mode across multiple successful
    Cloudflare trace probes. When selecting IP, prefers samples matching
    the dominant country.
    """
    valid_locs = [loc for loc, _ in trace_records if loc]
    dominant_loc = ""
    if valid_locs:
        dominant_loc = Counter(valid_locs).most_common(1)[0][0]

    matching_ips = [
        ip for loc, ip in trace_records
        if ip and (not dominant_loc or loc == dominant_loc)
    ]
    if matching_ips:
        dominant_ip = Counter(matching_ips).most_common(1)[0][0]
    else:
        all_ips = [ip for _, ip in trace_records if ip]
        dominant_ip = Counter(all_ips).most_common(1)[0][0] if all_ips else ""

    return dominant_loc, dominant_ip


def fetch_cloudflare_trace(port, timeout=8):
    rc, trace = curl_run([
        "-s",
        "-m", str(timeout),
        "--socks5-hostname", f"127.0.0.1:{port}",
        "https://www.cloudflare.com/cdn-cgi/trace",
    ], timeout)

    if rc != 0:
        return False, "", ""

    country, ip = parse_cloudflare_trace(trace)
    return bool(country), country, ip


# ============================================================
# MULTI-SAMPLE LATENCY ENGINE
# ============================================================

def compute_p95(samples):
    """
    Compute P95 using rank-index method:
        index = min(n - 1, int(0.95 * n))
    """
    if not samples:
        return 0.0

    ordered = sorted(float(v) for v in samples)
    n = len(ordered)
    idx = min(n - 1, int(0.95 * n))
    return float(ordered[idx])


def compute_latency_stats(
    samples,
    total_samples,
    min_success,
    max_latency_ms,
    max_p95_ms=8000.0,
):
    clean = [
        float(v) for v in samples
        if v is not None and float(v) > 0.0
    ]
    ok_count = len(clean)
    total = max(int(total_samples), 1)
    success_rate = round(min(1.0, max(0.0, ok_count / total)), 4)

    if ok_count == 0:
        return {
            "samples": [],
            "latency_samples_ok": 0,
            "latency_samples_total": int(total_samples),
            "success_rate": 0.0,
            "median": 0.0,
            "median_ping": 0.0,
            "p95": 0.0,
            "p95_ping": 0.0,
            "jitter": 0.0,
            "ping": 0.0,
            "passed": False,
            "reject_reason": "PING_FAILURE",
        }

    median_val = float(statistics.median(clean))
    p95_val = compute_p95(clean)
    jitter_val = max(0.0, p95_val - median_val)

    median_r = round(median_val, 2)
    p95_r = round(p95_val, 2)
    jitter_r = round(jitter_val, 2)

    reject_reason = ""
    if ok_count < int(min_success):
        reject_reason = "PING_FAILURE"
    elif median_val > float(max_latency_ms):
        reject_reason = "HIGH_LATENCY"
    elif p95_val > float(max_p95_ms):
        reject_reason = "UNSTABLE"

    return {
        "samples": clean,
        "latency_samples_ok": ok_count,
        "latency_samples_total": int(total_samples),
        "success_rate": success_rate,
        "median": median_r,
        "median_ping": median_r,
        "p95": p95_r,
        "p95_ping": p95_r,
        "jitter": jitter_r,
        "ping": median_r,
        "passed": reject_reason == "",
        "reject_reason": reject_reason,
    }


def _parse_latency_probe_output(output):
    if TRACE_TIME_MARKER in output:
        body, _, time_part = output.rpartition(TRACE_TIME_MARKER)
        return body, time_part.strip()
    return "", output.strip()


def measure_latency(port, cfg):
    count = max(
        1,
        int(cfg.get("latency_samples", cfg.get("ping_samples", 5))),
    )
    minimum = max(
        1,
        int(cfg.get("latency_min_success", cfg.get("ping_min_success", 3))),
    )
    timeout_s = float(
        cfg.get("latency_timeout_s", cfg.get("ping_sample_timeout_s", 5.0))
    )
    interval_s = max(
        0.0,
        float(cfg.get("latency_interval_s", cfg.get("ping_interval_s", 0.25))),
    )
    max_latency_ms = float(cfg.get("max_latency_ms", 5000.0))
    max_p95_ms = float(
        cfg.get("latency_max_p95_ms", cfg.get("ping_p95_max_ms", 8000.0))
    )

    samples = []
    trace_records = []
    probe_timeouts = 0

    for index in range(count):
        rc, output = curl_run([
            "-s",
            "-m", str(timeout_s),
            "--socks5-hostname", f"127.0.0.1:{port}",
            "-w", f"{TRACE_TIME_MARKER}%{{time_total}}",
            "https://www.cloudflare.com/cdn-cgi/trace",
        ], timeout_s)

        if rc == 28:
            probe_timeouts += 1

        if rc == 0:
            body, time_str = _parse_latency_probe_output(output)
            try:
                elapsed_ms = float(time_str) * 1000.0
                if elapsed_ms > 0.0:
                    samples.append(elapsed_ms)
                    if body:
                        loc, ip = parse_cloudflare_trace(body)
                        if loc or ip:
                            trace_records.append((loc, ip))
            except ValueError:
                pass

        if index < count - 1 and interval_s > 0.0:
            time.sleep(interval_s)

    stats = compute_latency_stats(
        samples=samples,
        total_samples=count,
        min_success=minimum,
        max_latency_ms=max_latency_ms,
        max_p95_ms=max_p95_ms,
    )

    dominant_loc, dominant_ip = resolve_dominant_country_ip(trace_records)
    stats["trace_records"] = trace_records
    stats["dominant_loc"] = dominant_loc
    stats["dominant_ip"] = dominant_ip
    stats["probe_timeouts"] = probe_timeouts
    return stats


# ============================================================
# QUALITY BATTERY (INDEPENDENT ELIGIBILITY GATE)
# ============================================================

def quality_battery(port, q, workdir):
    socks = ["--socks5-hostname", f"127.0.0.1:{port}"]
    devnull = "NUL" if os.name == "nt" else "/dev/null"

    # 1. Keep-alive
    n = q["ka_requests"]
    rc, output = curl_run([
        "-s",
        "-m", str(q["ka_req_timeout"]),
        *socks,
        "-o", devnull,
        "-w", "%{time_total}\n",
        *(["https://speed.cloudflare.com/__down?bytes=1"] * n),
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
        f"https://speed.cloudflare.com/__down?bytes={want}",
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
            not os.path.isfile(upload_file)
            or os.path.getsize(upload_file) != q["up_bytes"]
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
        "https://speed.cloudflare.com/__up",
    ], q["up_max"])

    if rc != 0 or output.strip() != "200":
        return False, "up"

    return True, ""


# ============================================================
# QUALITY SCORING & RANKING
# ============================================================

def calculate_quality_score(result):
    """
    Exact quality score formula (0-100, rounded to 2 decimal places):
        40/(1+median/500) + 25/(1+p95/800) + 20/(1+jitter/100) + 15*success_rate

    Quality battery is intentionally excluded from this formula and acts
    strictly as an independent eligibility gate.
    """
    median = max(
        0.0,
        float(result.get("median_ping", result.get("median", 0.0)) or 0.0),
    )
    p95 = max(
        0.0,
        float(result.get("p95_ping", result.get("p95", 0.0)) or 0.0),
    )
    jitter = max(0.0, float(result.get("jitter", 0.0) or 0.0))
    success_rate = max(
        0.0,
        min(1.0, float(result.get("success_rate", 0.0) or 0.0)),
    )

    score = (
        40.0 / (1.0 + median / 500.0)
        + 25.0 / (1.0 + p95 / 800.0)
        + 20.0 / (1.0 + jitter / 100.0)
        + 15.0 * success_rate
    )
    return round(score, 2)


def rank_results(results):
    """
    Rank nodes by (-quality_score, median_ping, p95_ping).
    """
    return sorted(
        results,
        key=lambda r: (
            -float(r.get("quality_score", 0.0)),
            float(
                r.get("median_ping", r.get("median", float("inf")))
            ),
            float(
                r.get("p95_ping", r.get("p95", float("inf")))
            ),
        ),
    )


# ============================================================
# GEMINI DEEP CHECK & MULTI-HEADER PARSER
# ============================================================

def parse_curl_http_response(raw_output):
    """
    Parse `curl -i` output that may include multiple consecutive HTTP
    response header blocks (e.g., proxy CONNECT 200, 100 Continue).
    Extracts the last valid HTTP header block and separates the body.
    """
    if not raw_output:
        return "", {}, ""

    text = raw_output
    last_header_block = ""
    pos = 0
    length = len(text)

    while pos < length:
        remaining = text[pos:]
        if not re.match(r"HTTP/\S+\s+\d{3}\b", remaining):
            break

        sep_match = re.search(r"\r?\n\r?\n", remaining)
        if sep_match:
            last_header_block = remaining[:sep_match.start()]
            pos += sep_match.end()
        else:
            last_header_block = remaining
            pos = length
            break

    if not last_header_block:
        return "", {}, raw_output

    body = text[pos:]
    lines = last_header_block.splitlines()
    status_line = lines[0] if lines else ""
    code_match = re.search(r"HTTP/\S+\s+(\d{3})\b", status_line)
    code = code_match.group(1) if code_match else ""

    headers = {}
    for line in lines[1:]:
        if ":" in line:
            key, _, val = line.partition(":")
            headers[key.strip().lower()] = val.strip()

    return code, headers, body


def extract_google_loc(body):
    if not body:
        return ""

    match = re.search(
        r'["\']vXmutd["\']\s*:\s*["\']%\.@\.\\?["\']'
        r'([A-Z]{2})\\?["\']',
        body,
    )
    return match.group(1).upper() if match else ""


def is_valid_gemini_redirect(location):
    loc_lower = (location or "").strip().lower()
    if not loc_lower:
        return False
    return (
        "support.google.com" not in loc_lower
        and any(dom in loc_lower for dom in VALID_GEMINI_REDIRECT_DOMAINS)
    )


def gemini_check(port, cfg):
    socks = ["--socks5-hostname", f"127.0.0.1:{port}"]

    retries = max(
        0,
        int(cfg.get("gemini_retries", cfg.get("gemini_retry", 1))),
    )
    retry_delay = max(0.0, float(cfg.get("gemini_retry_delay_s", 1.0)))
    timeout_s = float(cfg.get("gemini_timeout_s", 6.0))
    allowed_countries = cfg.get("allowed_countries", DEFAULT_ALLOWED)

    last_status = "GEMINI_BLOCKED"
    last_google_loc = ""

    for attempt in range(retries + 1):
        command = [
            "-s",
            "-i",
            "-m", str(timeout_s),
            "--max-redirs", "0",
            *socks,
            "-H",
            "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/130.0.0.0 Safari/537.36",
            "-H",
            "Accept-Language: en-US,en;q=0.9",
            "https://gemini.google.com/app",
        ]

        rc, output = curl_run(command, timeout_s)
        code, headers, body = parse_curl_http_response(output)
        location = headers.get("location", "").strip()

        # 1. Transient HTTP status -> retry
        if code in TRANSIENT_HTTP_CODES:
            last_status = f"HTTP_{code}"
            if attempt < retries:
                if retry_delay > 0:
                    time.sleep(retry_delay)
                continue
            return False, last_status, ""

        # 2. Extract geo-block / Google country signals before any retry
        body_lower = body.lower()
        blocked = any(pattern in body_lower for pattern in BLOCKED_PATTERNS)
        google_loc = extract_google_loc(body)
        if google_loc:
            last_google_loc = google_loc

        geo_ok = True
        if google_loc:
            if (
                google_loc in UNSUPPORTED_GEMINI_COUNTRIES
                or google_loc not in allowed_countries
            ):
                geo_ok = False

        # Definitive geo-block must NOT be retried
        if blocked or not geo_ok:
            return False, "GEMINI_BLOCKED", google_loc

        # Definitive redirect must NOT be retried
        if code in REDIRECT_HTTP_CODES:
            if rc == 0 and is_valid_gemini_redirect(location):
                return True, "PASS_GEMINI", google_loc
            return False, "GEMINI_BLOCKED", google_loc

        # 3. Transient transport error -> retry
        if rc != 0:
            last_status = (
                "GEMINI_TIMEOUT" if rc == 28 else f"GEMINI_NET_ERR_{rc}"
            )
            if attempt < retries:
                if retry_delay > 0:
                    time.sleep(retry_delay)
                continue
            return False, last_status, last_google_loc

        # 4. Definitive HTTP 200 evaluation
        if code == "200" and len(body) > MIN_GEMINI_HTML_LEN:
            return True, "PASS_GEMINI", google_loc

        # Any other definitive HTTP response (e.g., 403/404/short 200) -> no retry
        return False, "GEMINI_BLOCKED", google_loc

    return False, last_status, last_google_loc


# ============================================================
# SINGLE NODE TEST
# ============================================================

def test_config(xray_path, item, cfg, workdir):
    idx = worker_index()
    port = cfg["base_port"] + idx
    cfg_path = os.path.join(workdir, f"xray_w{idx}.json")

    outbound = link_outbound(item["raw"])

    result = {
        **item,
        "alive": False,
        "status": "DEAD",
        "loc": "",
        "ip": "",
        "ping": 0.0,
        "median": 0.0,
        "median_ping": 0.0,
        "p95": 0.0,
        "p95_ping": 0.0,
        "jitter": 0.0,
        "success_rate": 0.0,
        "latency_samples_ok": 0,
        "latency_samples_total": int(
            cfg.get("latency_samples", cfg.get("ping_samples", 5))
        ),
        "probe_timeouts": 0,
        "samples": [],
        "gemini": False,
        "google_loc": "",
        "quality_ok": True,
        "q_fail": "",
        "quality_score": 0.0,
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
                "udp": True,
            },
        }],
        "outbounds": [
            outbound,
            {"protocol": "freedom", "tag": "direct"},
        ],
    }

    proc = None

    try:
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(xray_config, f)

        proc = start_xray(
            xray_path,
            cfg_path,
            port,
            timeout=cfg.get("xray_ready_timeout_s", 4.0),
        )

        # Multi-sample latency & stability
        latency = measure_latency(port, cfg)
        result.update({
            "samples": latency["samples"],
            "latency_samples_ok": latency["latency_samples_ok"],
            "latency_samples_total": latency["latency_samples_total"],
            "probe_timeouts": latency.get("probe_timeouts", 0),
            "success_rate": latency["success_rate"],
            "median": latency["median"],
            "median_ping": latency["median_ping"],
            "p95": latency["p95"],
            "p95_ping": latency["p95_ping"],
            "jitter": latency["jitter"],
            "ping": latency["ping"],
        })

        if not latency["passed"]:
            result["status"] = latency["reject_reason"] or "UNSTABLE"
            return result

        # Country and egress IP:
        # Use dominant mode from successful latency trace probes when available;
        # fall back to independent Cloudflare trace probe otherwise.
        country = latency.get("dominant_loc", "")
        ip = latency.get("dominant_ip", "")

        if not country:
            trace_ok, t_country, t_ip = fetch_cloudflare_trace(port, timeout=8)
            if not trace_ok:
                result["status"] = "TRACE_FAILURE"
                return result
            country = t_country
            ip = t_ip or ip

        result.update({
            "alive": True,
            "loc": country,
            "ip": ip,
        })

        # Iran exception: must pass quality battery (and GreyNoise later)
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

            result["quality_score"] = calculate_quality_score(result)
            return result

        if country not in cfg["allowed_countries"]:
            result["status"] = "OTHER_COUNTRY"
            return result

        # Gemini deep check with selective retry
        gemini_ok, status, google_loc = gemini_check(port, cfg)
        result["gemini"] = gemini_ok
        result["google_loc"] = google_loc
        result["status"] = status

        # Independent quality battery eligibility check
        if cfg["quality"]["enabled"] and (
            gemini_ok or cfg["include_alive_no_gemini"]
        ):
            q_ok, reason = quality_battery(port, cfg["quality"], workdir)
            result["quality_ok"] = q_ok
            result["q_fail"] = reason

            if not q_ok:
                if gemini_ok:
                    result["status"] = "GEMINI_QFAIL"
                else:
                    result["status"] = "ALIVE_QFAIL"

        result["quality_score"] = calculate_quality_score(result)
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
# BOUNDED RUNTIME SCHEDULING
# ============================================================

def run_bounded_tests(
    items,
    test_fn,
    max_workers,
    deadline,
    on_result=None,
    poll_timeout=1.0,
    shutdown_grace_s=2.0,
):
    """
    Execute node tests with bounded in-flight concurrency (<= max_workers)
    and a strict monotonic deadline. Never submits the full item list at once.
    Performs controlled cancellation and shutdown without claiming hard-kill
    of active worker threads.
    """
    results = []
    cancelled = 0
    in_flight_timeout = 0
    budget_exhausted = False

    total_items = len(items)
    submitted_count = 0
    iterator = iter(items)
    workers = max(1, int(max_workers))
    pool = ThreadPoolExecutor(max_workers=workers)
    pending = {}

    def submit_next():
        nonlocal submitted_count
        if time.monotonic() >= deadline:
            return False
        try:
            item = next(iterator)
        except StopIteration:
            return False

        future = pool.submit(test_fn, item)
        pending[future] = item
        submitted_count += 1
        return True

    def collect_future(future):
        item = pending.pop(future, {})
        try:
            result = future.result()
        except Exception:
            result = {
                **item,
                "alive": False,
                "gemini": False,
                "quality_ok": False,
                "status": "ERROR",
                "quality_score": 0.0,
                "q_fail": "",
                "ping": 0.0,
                "median": 0.0,
                "median_ping": 0.0,
                "p95": 0.0,
                "p95_ping": 0.0,
                "jitter": 0.0,
                "success_rate": 0.0,
                "latency_samples_ok": 0,
            }
        results.append(result)
        if on_result is not None:
            on_result(result)

    try:
        for _ in range(min(workers, total_items)):
            if not submit_next():
                if time.monotonic() >= deadline:
                    budget_exhausted = True
                break

        while pending:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                budget_exhausted = True
                break

            completed, _ = concurrent.futures.wait(
                list(pending.keys()),
                timeout=min(remaining, poll_timeout),
                return_when=concurrent.futures.FIRST_COMPLETED,
            )

            for future in completed:
                collect_future(future)
                if time.monotonic() < deadline:
                    submit_next()
                else:
                    budget_exhausted = True

        if pending:
            # Collect already-completed futures and cancel queued ones
            for future in list(pending.keys()):
                if future.done():
                    collect_future(future)
                elif future.cancel():
                    pending.pop(future, None)
                    cancelled += 1

            # Brief controlled drain for tasks near completion
            if pending and shutdown_grace_s > 0:
                done_in_grace, _ = concurrent.futures.wait(
                    list(pending.keys()),
                    timeout=shutdown_grace_s,
                )
                for future in done_in_grace:
                    collect_future(future)

            in_flight_timeout = len(pending)

        unsubmitted = max(0, total_items - submitted_count)
    finally:
        pool.shutdown(
            wait=(in_flight_timeout == 0),
            cancel_futures=True,
        )

    return results, {
        "submitted": submitted_count,
        "completed": len(results),
        "cancelled": cancelled,
        "unsubmitted": unsubmitted,
        "in_flight_timeout": in_flight_timeout,
        "budget_exhausted": budget_exhausted,
    }


# ============================================================
# GREYNOISE
# ============================================================

def extract_candidate_ips(result):
    ips = set()

    egress = result.get("ip", "")
    if egress and re.match(r"^\d+\.\d+\.\d+\.\d+$", egress):
        ips.add(egress)

    match = re.search(
        r"@([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+):",
        result.get("raw", ""),
    )
    if match:
        ips.add(match.group(1))

    return ips


def query_greynoise_classification(ip, timeout=4):
    url = f"https://api.greynoise.io/v3/community/{ip}"
    req = urllib.request.Request(
        url, headers={"User-Agent": "curl/8.2.1"}
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8", "ignore"))
            return str(data.get("classification", "unknown")).lower()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "clean"
        return "error"
    except Exception:
        return "error"


def query_greynoise(ip, timeout=4):
    return query_greynoise_classification(ip, timeout=timeout)


def filter_candidates_by_greynoise(candidates, blocked, workers=5):
    if not candidates or not blocked:
        return list(candidates), []

    node_ips = {
        id(item): extract_candidate_ips(item)
        for item in candidates
    }

    unique_ips = sorted(set().union(*node_ips.values()))
    classifications = {}

    if unique_ips:
        with ThreadPoolExecutor(
            max_workers=min(workers, len(unique_ips))
        ) as pool:
            futures = {
                pool.submit(query_greynoise_classification, ip): ip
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


def filter_greynoise(candidates, blocked, workers=5):
    return filter_candidates_by_greynoise(candidates, blocked, workers=workers)


# ============================================================
# ELIGIBILITY, GROUPING & SUBSCRIPTION ASSEMBLY
# ============================================================

def categorize_and_rank_results(results, cfg):
    allowed_countries = cfg.get("allowed_countries", DEFAULT_ALLOWED)

    gemini_ok = [
        r for r in results
        if r.get("gemini")
        and r.get("quality_ok")
        and r.get("status") == "PASS_GEMINI"
    ]

    iran_ok = [
        r for r in results
        if r.get("loc") == "IR"
        and r.get("alive")
        and r.get("quality_ok")
        and r.get("status") == "PASS_IRAN"
    ]

    alive_only = [
        r for r in results
        if r.get("alive")
        and not r.get("gemini")
        and r.get("loc") in allowed_countries
        and r.get("loc") != "IR"
        and r.get("quality_ok")
    ]

    return (
        rank_results(gemini_ok),
        rank_results(iran_ok),
        rank_results(alive_only),
    )


def apply_greynoise_to_groups(gemini_ok, iran_ok, alive_only, cfg):
    if not cfg.get("greynoise_filter", True):
        return gemini_ok, iran_ok, alive_only, []

    include_alive = bool(cfg.get("include_alive_no_gemini", False))
    candidates = (
        list(gemini_ok)
        + list(iran_ok)
        + (list(alive_only) if include_alive else [])
    )

    if not candidates:
        return gemini_ok, iran_ok, alive_only, []

    _, gn_excluded = filter_candidates_by_greynoise(
        candidates,
        cfg.get("greynoise_block_classifications", {"suspicious", "malicious"}),
    )

    excluded_ids = {id(item) for item in gn_excluded}
    gemini_kept = [r for r in gemini_ok if id(r) not in excluded_ids]
    iran_kept = [r for r in iran_ok if id(r) not in excluded_ids]
    alive_kept = [r for r in alive_only if id(r) not in excluded_ids]

    return gemini_kept, iran_kept, alive_kept, gn_excluded


def build_final_subscription(gemini_ok, iran_ok, alive_only, cfg):
    final_links = []

    for result in gemini_ok:
        name = (
            build_prefix(result["loc"], True)
            + strip_old_prefix(result.get("name", "node"))
        )
        final_links.append(rename_link(result["raw"], name))

    # Iran nodes are always preserved when eligible (quality + GreyNoise),
    # even when include_alive_no_gemini=False.
    for result in iran_ok:
        name = (
            build_prefix("IR", False)
            + strip_old_prefix(result.get("name", "node"))
        )
        final_links.append(rename_link(result["raw"], name))

    if cfg.get("include_alive_no_gemini", False):
        for result in alive_only:
            name = (
                build_prefix(result["loc"], False)
                + strip_old_prefix(result.get("name", "node"))
            )
            final_links.append(rename_link(result["raw"], name))

    return final_links


# ============================================================
# SUMMARY & REPORTING
# ============================================================

def sub_short_name(url):
    match = re.search(r"github(?:usercontent)?\.com/([^/]+)/", url)
    owner = match.group(1) + "/" if match else ""
    tail = [part for part in url.rstrip("/").split("/") if part]
    return (owner + (tail[-1] if tail else ""))[:42]


def build_summary(
    results,
    gn_excluded,
    final_links,
    gemini_ok,
    iran_ok,
    alive_only,
    cfg,
    sched_stats,
    started_mono,
):
    allowed_countries = cfg.get("allowed_countries", DEFAULT_ALLOWED)
    alive_count = sum(1 for r in results if r.get("alive"))
    allowed_country_count = sum(
        1 for r in results
        if r.get("alive") and r.get("loc") in allowed_countries
    )
    iran_alive_count = sum(
        1 for r in results
        if r.get("alive") and r.get("loc") == "IR"
    )
    raw_gemini = sum(1 for r in results if r.get("gemini"))
    quality_rejects = sum(
        1 for r in results
        if r.get("alive") and not r.get("quality_ok")
    )

    valid_latency = [
        r for r in results
        if float(r.get("median_ping", r.get("median", 0.0)) or 0.0) > 0.0
    ]

    timeout_nodes = sum(
        1 for r in results
        if r.get("status") in ("XRAY_START_FAILURE", "GEMINI_TIMEOUT")
        or (
            r.get("status") == "PING_FAILURE"
            and r.get("probe_timeouts", 0) > 0
        )
    )
    in_flight_timeout = int(sched_stats.get("in_flight_timeout", 0))
    cancelled = int(sched_stats.get("cancelled", 0))
    unsubmitted = int(sched_stats.get("unsubmitted", 0))
    budget_exhausted = bool(sched_stats.get("budget_exhausted", False))

    elapsed_s = max(0.0, time.monotonic() - started_mono)
    budget_min = float(cfg.get("runtime_budget_min", 90.0))
    budget_s = max(budget_min * 60.0, 1e-6)
    elapsed_min = round(elapsed_s / 60.0, 2)
    budget_pct = round(min(100.0, (elapsed_s / budget_s) * 100.0), 1)

    return {
        "tested": len(results),
        "alive": alive_count,
        "allowed_country": allowed_country_count,
        "iran_alive": iran_alive_count,
        "raw_gemini": raw_gemini,
        "quality_rejects": quality_rejects,
        "gn_excluded": len(gn_excluded),
        "in_sub": len(final_links),
        "final_gemini": len(gemini_ok),
        "final_iran": len(iran_ok),
        "final_alive_only": (
            len(alive_only) if cfg.get("include_alive_no_gemini", False) else 0
        ),
        "timeouts": timeout_nodes + in_flight_timeout,
        "in_flight_timeout": in_flight_timeout,
        "cancelled": cancelled,
        "unsubmitted": unsubmitted,
        "elapsed_min": elapsed_min,
        "budget_min": budget_min,
        "budget_pct": budget_pct,
        "budget_exhausted": budget_exhausted,
        "median_ping": round(
            statistics.median([
                float(r.get("median_ping", r.get("median", 0.0)))
                for r in valid_latency
            ]),
            2,
        ) if valid_latency else 0.0,
        "median_p95": round(
            statistics.median([
                float(r.get("p95_ping", r.get("p95", 0.0)))
                for r in valid_latency
            ]),
            2,
        ) if valid_latency else 0.0,
        "median_jitter": round(
            statistics.median([
                float(r.get("jitter", 0.0))
                for r in valid_latency
            ]),
            2,
        ) if valid_latency else 0.0,
        "avg_success_rate": round(
            statistics.mean([
                float(r.get("success_rate", 0.0))
                for r in valid_latency
            ]),
            4,
        ) if valid_latency else 0.0,
        "avg_quality_score": round(
            statistics.mean([
                float(r.get("quality_score", 0.0))
                for r in gemini_ok
            ]),
            2,
        ) if gemini_ok else 0.0,
    }


def write_report(
    path,
    sub_stats,
    summary,
    gemini_nodes,
    started,
    prefix,
    iran_nodes=None,
    alive_only_nodes=None,
):
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    run_id = os.environ.get("GITHUB_RUN_ID", "")

    run_link = (
        f"https://github.com/{repo}/actions/runs/{run_id}"
        if repo and run_id else "Local run"
    )

    budget_status = (
        "REACHED (deadline stopped new tasks)"
        if summary.get("budget_exhausted")
        else "WITHIN BUDGET"
    )

    lines = [
        "# Github-Gemini — Build Report",
        "",
        f"- **Run:** {run_link}",
        f"- **Date UTC:** {time.strftime('%Y-%m-%d %H:%M')}",
        f"- **Duration:** {round((time.time() - started) / 60.0, 2)} min",
        (
            f"- **Runtime Budget:** {summary.get('elapsed_min', 0)} / "
            f"{summary.get('budget_min', 90)} min "
            f"({summary.get('budget_pct', 0)}%) — {budget_status}"
        ),
        "",
        "## Funnel",
        "",
        f"- Tested: {summary['tested']}",
        f"- Alive: {summary['alive']}",
        f"- Allowed country: {summary.get('allowed_country', 0)}",
        f"- Iran alive: {summary.get('iran_alive', 0)}",
        f"- Gemini pass: {summary['raw_gemini']}",
        f"- Quality fail: {summary['quality_rejects']}",
        f"- GreyNoise reject: {summary['gn_excluded']}",
        f"- Timeouts: {summary.get('timeouts', 0)} "
        f"(in-flight at deadline: {summary.get('in_flight_timeout', 0)})",
        f"- Cancelled: {summary.get('cancelled', 0)} "
        f"(unsubmitted after deadline: {summary.get('unsubmitted', 0)})",
        f"- Final subscription: {summary['in_sub']} "
        f"(Gemini: {summary.get('final_gemini', len(gemini_nodes))}, "
        f"Iran: {summary.get('final_iran', len(iran_nodes or []))}, "
        f"Alive-only: {summary.get('final_alive_only', 0)})",
        "",
        "## Latency and stability",
        "",
        f"- Median ping: {summary['median_ping']} ms",
        f"- Median P95: {summary['median_p95']} ms",
        f"- Median jitter: {summary['median_jitter']} ms",
        f"- Mean probe success rate: {summary.get('avg_success_rate', 0.0) * 100:.1f}%",
        f"- Mean Gemini quality score: {summary.get('avg_quality_score', 0.0)}",
        "",
        "## Gemini nodes ranking",
        "",
        "| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |",
        "|---:|---|---:|---:|---:|---:|---:|---:|",
    ]

    for index, node in enumerate(gemini_nodes, 1):
        ping_val = node.get("ping", node.get("median_ping", node.get("median", 0)))
        med_val = node.get("median_ping", node.get("median", 0))
        p95_val = node.get("p95_ping", node.get("p95", 0))
        lines.append(
            f"| {index} | {node['loc']} | "
            f"{node['quality_score']:.2f} | "
            f"{ping_val} | {med_val} | {p95_val} | "
            f"{node['jitter']} | "
            f"{node['success_rate'] * 100:.0f}% |"
        )

    if iran_nodes:
        lines += [
            "",
            "## Iran nodes ranking",
            "",
            "| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |",
            "|---:|---|---:|---:|---:|---:|---:|---:|",
        ]
        for index, node in enumerate(iran_nodes, 1):
            ping_val = node.get("ping", node.get("median_ping", node.get("median", 0)))
            med_val = node.get("median_ping", node.get("median", 0))
            p95_val = node.get("p95_ping", node.get("p95", 0))
            lines.append(
                f"| {index} | {node['loc']} | "
                f"{node['quality_score']:.2f} | "
                f"{ping_val} | {med_val} | {p95_val} | "
                f"{node['jitter']} | "
                f"{node['success_rate'] * 100:.0f}% |"
            )

    lines += [
        "",
        "## Per-subscription statistics",
        "",
        "| Subscription | Fetched | Unique | Alive | Gemini |",
        "|---|---:|---:|---:|---:|",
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
        "",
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
    started_wall = time.time()
    started_mono = time.monotonic()

    parser = argparse.ArgumentParser(
        description="Github-Gemini Subscription Builder v2.1"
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

    deadline = started_mono + cfg["runtime_budget_min"] * 60.0

    print("=" * 75)
    print("       GITHUB-GEMINI SUBSCRIPTION BUILDER v2.1")
    print("=" * 75)
    print(
        f"Workers={cfg['workers']} | "
        f"Samples={cfg['latency_samples']} | "
        f"MinSuccess={cfg['latency_min_success']} | "
        f"MaxMedian={cfg['max_latency_ms']}ms | "
        f"MaxP95={cfg['latency_max_p95_ms']}ms"
    )
    print(
        f"Runtime budget={cfg['runtime_budget_min']} minutes | "
        f"RequireFP={cfg['require_fingerprint']} | "
        f"IncludeAliveNoGemini={cfg['include_alive_no_gemini']}"
    )

    # --------------------------------------------------------
    # 1. Collect
    # --------------------------------------------------------

    if args.configs_file:
        items, sub_stats = load_local_configs(
            args.configs_file,
            cfg["require_fingerprint"],
        )
    else:
        urls = settings.get("subscription_urls", [])
        if not urls:
            print("[!] No subscription URLs found.")
            sys.exit(2)

        print(f"[*] Downloading {len(urls)} subscriptions...")
        items, sub_stats = collect_items(
            urls,
            cfg["require_fingerprint"],
        )

    total_no_fp = sum(st.get("no_fp", 0) for st in sub_stats)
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
        print(f"[DRY RUN] Parseable: {parseable}/{len(items)}")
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
        os.environ.get("RUNNER_TEMP", os.environ.get("TEMP", "/tmp")),
        "gemini_tester",
    )
    os.makedirs(workdir, exist_ok=True)

    # --------------------------------------------------------
    # 3. Bounded parallel testing
    # --------------------------------------------------------

    print(
        f"[*] Testing {len(items)} configs "
        f"with {cfg['workers']} workers..."
    )

    done_counter = [0]

    def log_result(result):
        done_counter[0] += 1
        done = done_counter[0]
        status = result.get("status", "ERROR")
        name = result.get("name", "unknown")[:35]

        if status == "PASS_GEMINI":
            tprint(
                f"[{done}] PASS {result['loc']} "
                f"score={result['quality_score']:.2f} "
                f"ping={result['ping']:.0f}ms "
                f"P95={result['p95']:.0f}ms "
                f"jitter={result['jitter']:.0f}ms "
                f"ok={result['latency_samples_ok']}/{result['latency_samples_total']} "
                f"{name}"
            )
        elif status == "PASS_IRAN":
            tprint(
                f"[{done}] IRAN "
                f"score={result['quality_score']:.2f} "
                f"ping={result['ping']:.0f}ms "
                f"P95={result['p95']:.0f}ms "
                f"{name}"
            )
        else:
            tprint(f"[{done}] {status:<20} {name}")

    results, sched_stats = run_bounded_tests(
        items=items,
        test_fn=lambda item: test_config(xray_path, item, cfg, workdir),
        max_workers=cfg["workers"],
        deadline=deadline,
        on_result=log_result,
    )

    if sched_stats["budget_exhausted"]:
        print(
            "[!] Runtime budget reached. Stopped scheduling new tasks. "
            f"Cancelled before start: {sched_stats['cancelled']} | "
            f"Unsubmitted: {sched_stats['unsubmitted']} | "
            f"In-flight at shutdown (not hard-killed): "
            f"{sched_stats['in_flight_timeout']}"
        )

    # --------------------------------------------------------
    # 4. Categorize & independently rank groups
    # --------------------------------------------------------

    gemini_ok, iran_ok, alive_only = categorize_and_rank_results(results, cfg)

    # --------------------------------------------------------
    # 5. GreyNoise (applied to Gemini, Iran, and eligible alive-only)
    # --------------------------------------------------------

    if cfg["greynoise_filter"]:
        cand_count = (
            len(gemini_ok)
            + len(iran_ok)
            + (len(alive_only) if cfg["include_alive_no_gemini"] else 0)
        )
        if cand_count:
            print(f"[*] GreyNoise checking {cand_count} candidates...")

    gemini_ok, iran_ok, alive_only, gn_excluded = apply_greynoise_to_groups(
        gemini_ok, iran_ok, alive_only, cfg
    )

    # --------------------------------------------------------
    # 6. Final subscription
    # --------------------------------------------------------

    final_links = build_final_subscription(
        gemini_ok, iran_ok, alive_only, cfg
    )

    # --------------------------------------------------------
    # 7. Per-subscription & global statistics
    # --------------------------------------------------------

    by_sub = {st["url"]: st for st in sub_stats}
    for result in results:
        st = by_sub.get(result.get("sub"))
        if not st:
            continue
        if result.get("alive"):
            st["alive"] += 1
        if result.get("gemini"):
            st["gemini"] += 1

    summary = build_summary(
        results=results,
        gn_excluded=gn_excluded,
        final_links=final_links,
        gemini_ok=gemini_ok,
        iran_ok=iran_ok,
        alive_only=alive_only,
        cfg=cfg,
        sched_stats=sched_stats,
        started_mono=started_mono,
    )

    # --------------------------------------------------------
    # 8. Console report
    # --------------------------------------------------------

    print()
    print("=" * 75)
    print("FINAL REPORT")
    print("=" * 75)
    print(f"Tested: {summary['tested']}")
    print(f"Alive: {summary['alive']}")
    print(f"Allowed country: {summary['allowed_country']}")
    print(f"Iran alive: {summary['iran_alive']}")
    print(f"Gemini pass: {summary['raw_gemini']}")
    print(f"Quality fail: {summary['quality_rejects']}")
    print(f"GreyNoise reject: {summary['gn_excluded']}")
    print(
        f"Timeouts: {summary['timeouts']} "
        f"(in-flight at deadline: {summary['in_flight_timeout']})"
    )
    print(
        f"Cancelled: {summary['cancelled']} "
        f"(unsubmitted: {summary['unsubmitted']})"
    )
    print(
        f"Runtime budget: {summary['elapsed_min']} / {summary['budget_min']} min "
        f"({summary['budget_pct']}%) "
        f"[{'EXHAUSTED' if summary['budget_exhausted'] else 'OK'}]"
    )
    print(f"Median ping: {summary['median_ping']} ms")
    print(f"Median P95: {summary['median_p95']} ms")
    print(f"Median jitter: {summary['median_jitter']} ms")
    print(f"Mean probe success rate: {summary['avg_success_rate'] * 100:.1f}%")
    print(f"Mean Gemini quality score: {summary['avg_quality_score']}")
    print()
    print(f"FINAL SUBSCRIPTION: {summary['in_sub']}")
    print(
        f"Gemini: {summary['final_gemini']} | "
        f"Iran: {summary['final_iran']} | "
        f"Alive-only: {summary['final_alive_only']}"
    )

    print()
    print("TOP GEMINI NODES")
    print("-" * 75)
    for index, result in enumerate(gemini_ok[:20], 1):
        print(
            f"{index:>2}. {result['loc']} "
            f"Score={result['quality_score']:>6.2f} "
            f"Ping={result['ping']:>7.2f} "
            f"Median={result['median']:>7.2f} "
            f"P95={result['p95']:>7.2f} "
            f"Jitter={result['jitter']:>7.2f} "
            f"Succ={result['success_rate'] * 100:>3.0f}% "
            f"{result['name'][:22]}"
        )

    if iran_ok:
        print()
        print("TOP IRAN NODES")
        print("-" * 75)
        for index, result in enumerate(iran_ok[:10], 1):
            print(
                f"{index:>2}. IR "
                f"Score={result['quality_score']:>6.2f} "
                f"Ping={result['ping']:>7.2f} "
                f"P95={result['p95']:>7.2f} "
                f"Jitter={result['jitter']:>7.2f} "
                f"{result['name'][:25]}"
            )

    print()
    print("PER-SUBSCRIPTION STATS")
    print("-" * 75)
    for st in sub_stats:
        print(
            f"{sub_short_name(st['url']):<42} "
            f"fetched={st['fetched']:>5} "
            f"uniq={st['unique']:>5} "
            f"alive={st['alive']:>4} "
            f"gemini={st['gemini']:>4}"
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

    plain_file = os.path.abspath(f"{args.out_prefix}-plain.txt")
    b64_file = os.path.abspath(f"{args.out_prefix}.txt")

    with open(plain_file, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(final_links) + "\n")

    blob = base64.b64encode(
        "\n".join(final_links).encode("utf-8")
    ).decode()

    with open(b64_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(blob + "\n")

    report_path = os.path.abspath("REPORT.md")
    write_report(
        report_path,
        sub_stats,
        summary,
        gemini_ok,
        started_wall,
        args.out_prefix,
        iran_nodes=iran_ok,
        alive_only_nodes=alive_only,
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
        f"Total runtime: {(time.time() - started_wall) / 60.0:.2f} minutes"
    )


if __name__ == "__main__":
    main()
