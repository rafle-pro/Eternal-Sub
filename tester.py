#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Github-Gemini Subscription Builder
Version: 2.6 - Dual-Core (Xray v26 Compat + sing-box AnyTLS), Throughput Ranking & High-Stability Engine

Pipeline:
Download -> Parse & Pre-validate -> Deduplicate -> Endpoint TCP Precheck
-> Core readiness (Xray / sing-box with root-cause stderr capture)
-> Multi-sample latency (fail-fast + connect-timeout) -> Stability analysis
-> Cloudflare trace dominant Country/IP
-> Gemini deep check with selective retry -> Quality & Throughput battery
-> Sustained stability re-check -> Composite Throughput + Quality ranking
-> Score & Egress-IP filtering -> GreyNoise
-> Subscription output & Diagnostic Report

Python stdlib only.
"""

import argparse
import base64
import concurrent.futures
import ipaddress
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

SCHEMES = ("vless://", "vmess://", "trojan://", "anytls://")

DEFAULT_ALLOWED_PROTOCOLS = {"vless", "vmess", "trojan", "anytls"}

CURL = "curl.exe" if os.name == "nt" else "curl"

FLAG_GEMINI = "\u264a"
FLAG_BELIZE = "\U0001f1e7\U0001f1ff"
FLAG_WORLD = "\U0001f310"

TRACE_TIME_MARKER = "\n__CF_TIME_TOTAL__:"

SUPPORTED_NETWORKS = {
    "tcp", "ws", "grpc", "http", "httpupgrade", "xhttp", "kcp",
}

VALID_REALITY_NETWORKS = {"tcp", "xhttp", "grpc"}

UDP_NETWORKS = {"kcp"}

VALID_VLESS_FLOWS = {
    "xtls-rprx-vision",
    "xtls-rprx-vision-udp443",
}

VALID_VMESS_SECURITIES = {
    "aes-128-gcm",
    "chacha20-poly1305",
    "auto",
    "none",
    "zero",
}

DEFAULT_ALLOWED = {
    "DE", "NL", "FR", "GB", "TR", "CH", "FI", "SE", "NO",
    "BE", "IE", "AE", "AT", "PL", "IT", "ES", "CZ", "RO",
}

UNSUPPORTED_GEMINI_COUNTRIES = {
    "RU", "IR", "CN", "KP", "CU", "SY", "BY",
}

ALLOWED_GEMINI_REDIRECT_HOSTS = {
    "gemini.google.com",
    "accounts.google.com",
    "consent.google.com",
    "myaccount.google.com",
    "gds.google.com",
}

BLOCKED_REDIRECT_PATH_FRAGMENTS = (
    "/sorry",
    "/unsupported",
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

SINGBOX_CANDIDATES_WIN = [
    r"C:\v2rayN\bin\sing_box\sing-box.exe",
    r"C:\Program Files\sing-box\sing-box.exe",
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
# CUSTOM EXCEPTIONS
# ============================================================

class XrayStartError(RuntimeError):
    def __init__(self, status, detail=""):
        self.status = status
        self.detail = detail
        msg = f"{status}: {detail}" if detail else status
        super().__init__(msg)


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
                settings, ("latency_min_success", "ping_min_success"), 4
            )
        ),
    )
    latency_timeout_s = float(
        _pick_setting(
            settings, ("latency_timeout_s", "ping_sample_timeout_s"), 4.0
        )
    )
    latency_connect_timeout_s = float(
        _pick_setting(
            settings,
            ("latency_connect_timeout_s",),
            min(2.5, latency_timeout_s),
        )
    )
    latency_interval_s = max(
        0.0,
        float(
            _pick_setting(
                settings, ("latency_interval_s", "ping_interval_s"), 0.2
            )
        ),
    )
    latency_max_p95_ms = float(
        _pick_setting(
            settings, ("latency_max_p95_ms", "ping_p95_max_ms"), 8000.0
        )
    )
    max_jitter_raw = _pick_setting(
        settings, ("max_jitter_ms", "latency_max_jitter_ms"), 800.0
    )
    max_jitter_ms = (
        float(max_jitter_raw) if max_jitter_raw not in (None, False) else 0.0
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

    raw_allowed_protocols = settings.get("allowed_protocols")
    if raw_allowed_protocols is None:
        allowed_protocols = set(DEFAULT_ALLOWED_PROTOCOLS)
    else:
        allowed_protocols = {
            str(p).strip().lower()
            for p in raw_allowed_protocols
            if str(p).strip()
        }

    return {
        "workers": max(
            1, int(arg_workers or settings.get("workers", 32))
        ),
        "max_latency_ms": float(settings.get("max_latency_ms", 5000)),
        "gemini_timeout_s": float(settings.get("gemini_timeout_s", 8)),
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
        "require_fingerprint_anytls": bool(
            settings.get("require_fingerprint_anytls", False)
        ),
        "allow_insecure_tls": bool(
            settings.get("allow_insecure_tls", False)
        ),
        "block_ws_non_443": bool(
            settings.get("block_ws_non_443", True)
        ),
        "block_grpc": bool(
            settings.get("block_grpc", False)
        ),
        "block_ir_domains": bool(
            settings.get("block_ir_domains", False)
        ),
        "strict_xray_v26_compat": bool(
            settings.get("strict_xray_v26_compat", False)
        ),
        "allowed_protocols": allowed_protocols,
        "tcp_precheck": bool(settings.get("tcp_precheck", True)),
        "tcp_precheck_timeout_s": max(
            0.3, float(settings.get("tcp_precheck_timeout_s", 2.0))
        ),
        "tcp_precheck_workers": max(
            1, int(settings.get("tcp_precheck_workers", 128))
        ),
        "fail_fast_latency": bool(
            settings.get("fail_fast_latency", True)
        ),
        "min_quality_score": float(
            settings.get("min_quality_score", 45.0)
        ),
        "dedup_egress_ip": bool(
            settings.get("dedup_egress_ip", True)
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
        "latency_connect_timeout_s": latency_connect_timeout_s,
        "latency_interval_s": latency_interval_s,
        "latency_max_p95_ms": latency_max_p95_ms,
        "max_jitter_ms": max_jitter_ms,

        # Sustained stability re-check (final candidates only)
        "sustained": {
            "enabled": bool(settings.get("sustained_check", True)),
            "delay_s": max(0.0, float(settings.get("sustained_delay_s", 2.0))),
            "probes": max(1, int(settings.get("sustained_probes", 3))),
            "min_success": max(
                1, int(settings.get("sustained_min_success", 3))
            ),
            "timeout_s": max(
                1.0, float(settings.get("sustained_timeout_s", 4.0))
            ),
        },

        # Gemini retry (canonical keys)
        "gemini_retries": gemini_retries,
        "gemini_retry_delay_s": gemini_retry_delay_s,

        # Quality & throughput battery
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
        host, sep, rest = value[1:].partition("]")
        if not sep:
            raise ValueError("Invalid IPv6 host")
        return host.strip(), int(rest.lstrip(":"))

    host, sep, port = value.rpartition(":")
    if not sep:
        raise ValueError("Missing port")
    return host.strip(), int(port)


def _valid_port(port):
    return isinstance(port, int) and 1 <= port <= 65535


def _valid_host(host):
    return bool(host) and not any(ch.isspace() for ch in host)


def _is_ip_literal(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def _is_private_or_local_host(host):
    h = (host or "").strip().rstrip(".").lower()
    if not h or h == "localhost" or h.endswith(".local") or h.endswith(".lan"):
        return True
    try:
        ip = ipaddress.ip_address(h)
        return ip.is_private or ip.is_loopback or ip.is_link_local
    except ValueError:
        return False


def _valid_reality_pbk(pbk):
    if not pbk or not re.fullmatch(r"[A-Za-z0-9_-]{42,44}=*", pbk):
        return False
    padded = pbk.rstrip("=")
    padded += "=" * ((4 - len(padded) % 4) % 4)
    try:
        decoded = base64.urlsafe_b64decode(padded.encode("ascii"))
        return len(decoded) == 32
    except Exception:
        return False


def _valid_reality_sid(sid):
    if not sid:
        return True
    return (
        len(sid) <= 16
        and len(sid) % 2 == 0
        and bool(re.fullmatch(r"[0-9a-fA-F]+", sid))
    )


def _parse_bool_flag(value):
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return str(value).strip().lower() in ("1", "true", "yes", "on")


def _normalize_network(net):
    val = str(net or "tcp").strip().lower()
    if val in ("", "raw"):
        return "tcp"
    if val in ("h2", "http"):
        return "http"
    if val in ("splithttp", "xhttp"):
        return "xhttp"
    return val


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


def find_singbox(explicit=None):
    if explicit:
        return explicit if os.path.isfile(explicit) else None

    for path in SINGBOX_CANDIDATES_WIN:
        if os.path.isfile(path):
            return path

    for path in (
        "./bin/sing-box",
        "./bin/sing-box.exe",
        "./sing-box",
        "./sing-box.exe",
    ):
        if os.path.isfile(path):
            return os.path.abspath(path)

    binary = "sing-box.exe" if os.name == "nt" else "sing-box"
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
# LINK PARSERS & PRE-VALIDATION
# ============================================================

def _attach_transport_settings(ss, net, path, host, service_name="", mode=""):
    if net == "ws":
        ws = {"path": path or "/", "headers": {}}
        if host:
            ws["headers"]["Host"] = host
        ss["wsSettings"] = ws
    elif net == "grpc":
        ss["grpcSettings"] = {
            "serviceName": (service_name or path or "").lstrip("/"),
            "multiMode": False,
        }
    elif net == "httpupgrade":
        hu = {"path": path or "/"}
        if host:
            hu["host"] = host
        ss["httpupgradeSettings"] = hu
    elif net == "http":
        hs = {"path": path or "/"}
        if host:
            hs["host"] = [host]
        ss["httpSettings"] = hs
    elif net == "xhttp":
        xh = {"path": path or "/"}
        if host:
            xh["host"] = host
        if mode:
            xh["mode"] = mode
        ss["xhttpSettings"] = xh


def parse_vless(link, allow_insecure_override=None):
    raw = link[8:].split("#", 1)[0]

    if "@" not in raw:
        return None

    uuid, rest = raw.rsplit("@", 1)
    uuid = urllib.parse.unquote(uuid).strip()
    if not uuid or any(ch.isspace() for ch in uuid):
        return None

    hp, _, query = rest.partition("?")
    addr, port = split_host_port(hp)
    if not _valid_host(addr) or not _valid_port(port):
        return None

    p = parse_params(query)

    net = _normalize_network(p.get("type", "tcp"))
    if net not in SUPPORTED_NETWORKS:
        return None

    sec = (p.get("security") or "none").strip().lower()
    if sec not in ("none", "tls", "reality"):
        return None

    sni = (p.get("sni") or p.get("servername") or addr).strip()
    fp = (p.get("fp") or "").strip()
    path = p.get("path", "/")
    host = (p.get("host") or "").strip()

    flow = (p.get("flow") or "").strip()
    if flow.lower() == "none":
        flow = ""
    if flow:
        if (
            flow not in VALID_VLESS_FLOWS
            or net != "tcp"
            or sec not in ("tls", "reality")
        ):
            return None

    encryption = (p.get("encryption") or "none").strip() or "none"
    user = {"id": uuid, "encryption": encryption}
    if flow:
        user["flow"] = flow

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
        pbk = (p.get("pbk") or "").strip()
        sid = (p.get("sid") or "").strip()
        if not _valid_reality_pbk(pbk) or not _valid_reality_sid(sid):
            return None
        ss["realitySettings"] = {
            "show": False,
            "fingerprint": fp or "chrome",
            "serverName": sni,
            "publicKey": pbk,
            "shortId": sid,
        }
    elif sec == "tls":
        link_insecure = _parse_bool_flag(
            p.get("allowinsecure") or p.get("insecure")
        )
        allow_insecure = (
            bool(allow_insecure_override)
            if allow_insecure_override is not None
            else link_insecure
        )
        tls = {
            "serverName": sni,
            "allowInsecure": allow_insecure,
        }
        if fp:
            tls["fingerprint"] = fp
        ss["tlsSettings"] = tls

    _attach_transport_settings(
        ss,
        net=net,
        path=path,
        host=host,
        service_name=p.get("servicename", path),
        mode=p.get("mode", ""),
    )

    return outbound


def parse_vmess(link, allow_insecure_override=None):
    try:
        obj = json.loads(b64_decode(link[8:].split("#", 1)[0]))
    except Exception:
        return None

    if not isinstance(obj, dict):
        return None

    addr = str(obj.get("add") or "").strip()
    uid = str(obj.get("id") or "").strip()
    if not _valid_host(addr) or not uid or any(ch.isspace() for ch in uid):
        return None

    try:
        port = int(obj.get("port", 443))
    except (TypeError, ValueError):
        return None

    if not _valid_port(port):
        return None

    net = _normalize_network(obj.get("net") or "tcp")
    if net not in SUPPORTED_NETWORKS:
        return None

    raw_tls = obj.get("tls")
    if isinstance(raw_tls, bool):
        sec = "tls" if raw_tls else "none"
    else:
        sec = str(raw_tls or "none").strip().lower()
    if sec in ("", "0", "false", "no"):
        sec = "none"
    if sec not in ("none", "tls"):
        return None

    try:
        alter_id = int(obj.get("aid") or 0)
    except (TypeError, ValueError):
        alter_id = 0

    scy = str(obj.get("scy") or "auto").strip().lower()
    if scy not in VALID_VMESS_SECURITIES:
        scy = "auto"

    outbound = {
        "tag": "proxy",
        "protocol": "vmess",
        "settings": {
            "vnext": [{
                "address": addr,
                "port": port,
                "users": [{
                    "id": uid,
                    "alterId": alter_id,
                    "security": scy,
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
        link_insecure = _parse_bool_flag(
            obj.get("allowInsecure")
            if "allowInsecure" in obj
            else obj.get("insecure")
        )
        allow_insecure = (
            bool(allow_insecure_override)
            if allow_insecure_override is not None
            else link_insecure
        )
        tls = {
            "serverName": str(
                obj.get("sni") or obj.get("host") or addr
            ).strip(),
            "allowInsecure": allow_insecure,
        }
        if obj.get("fp"):
            tls["fingerprint"] = str(obj["fp"]).strip()
        ss["tlsSettings"] = tls

    _attach_transport_settings(
        ss,
        net=net,
        path=str(obj.get("path") or "/"),
        host=str(obj.get("host") or "").strip(),
        service_name=str(obj.get("path") or ""),
    )

    return outbound


def parse_trojan(link, allow_insecure_override=None):
    raw = link[9:].split("#", 1)[0]

    if "@" not in raw:
        return None

    password, rest = raw.rsplit("@", 1)
    password = urllib.parse.unquote(password).strip()
    if not password:
        return None

    hp, _, query = rest.partition("?")
    addr, port = split_host_port(hp)
    if not _valid_host(addr) or not _valid_port(port):
        return None

    p = parse_params(query)

    net = _normalize_network(p.get("type", "tcp"))
    if net not in SUPPORTED_NETWORKS:
        return None

    sec = (p.get("security") or "tls").strip().lower()
    if sec not in ("none", "tls", "reality"):
        return None

    sni = (p.get("sni") or p.get("peer") or addr).strip()
    fp = (p.get("fp") or "").strip()
    path = p.get("path", "/")
    host = (p.get("host") or "").strip()

    outbound = {
        "tag": "proxy",
        "protocol": "trojan",
        "settings": {
            "servers": [{
                "address": addr,
                "port": port,
                "password": password,
            }]
        },
        "streamSettings": {
            "network": net,
            "security": sec,
        },
    }

    ss = outbound["streamSettings"]

    if sec == "reality":
        pbk = (p.get("pbk") or "").strip()
        sid = (p.get("sid") or "").strip()
        if not _valid_reality_pbk(pbk) or not _valid_reality_sid(sid):
            return None
        ss["realitySettings"] = {
            "show": False,
            "fingerprint": fp or "chrome",
            "serverName": sni,
            "publicKey": pbk,
            "shortId": sid,
        }
    elif sec == "tls":
        link_insecure = _parse_bool_flag(
            p.get("allowinsecure") or p.get("insecure")
        )
        allow_insecure = (
            bool(allow_insecure_override)
            if allow_insecure_override is not None
            else link_insecure
        )
        tls = {
            "serverName": sni,
            "allowInsecure": allow_insecure,
        }
        if fp:
            tls["fingerprint"] = fp
        ss["tlsSettings"] = tls

    _attach_transport_settings(
        ss,
        net=net,
        path=path,
        host=host,
        service_name=p.get("servicename", path),
        mode=p.get("mode", ""),
    )

    return outbound


def parse_anytls(link, allow_insecure_override=None):
    raw = link[9:].split("#", 1)[0]

    if "@" not in raw:
        return None

    password, rest = raw.rsplit("@", 1)
    password = urllib.parse.unquote(password).strip()
    if not password:
        return None

    hp, _, query = rest.partition("?")
    hp = hp.rstrip("/")
    if not hp:
        return None

    try:
        if hp.startswith("["):
            host_part, sep, port_rest = hp[1:].partition("]")
            if not sep:
                return None
            addr = host_part.strip()
            port_str = port_rest.lstrip(":")
            port = int(port_str) if port_str else 443
        elif ":" in hp:
            addr, port = split_host_port(hp)
        else:
            addr, port = hp.strip(), 443
    except (TypeError, ValueError):
        return None

    if not _valid_host(addr) or not _valid_port(port):
        return None

    p = parse_params(query)

    link_insecure = _parse_bool_flag(
        p.get("insecure") if "insecure" in p else p.get("allowinsecure")
    )
    allow_insecure = (
        bool(allow_insecure_override)
        if allow_insecure_override is not None
        else link_insecure
    )

    tls = {
        "enabled": True,
        "insecure": allow_insecure,
    }

    sni = (
        p.get("sni") or p.get("servername") or p.get("peer") or ""
    ).strip()
    if sni:
        tls["server_name"] = sni
    elif not _is_ip_literal(addr):
        tls["server_name"] = addr

    raw_alpn = (p.get("alpn") or "").strip()
    if raw_alpn:
        alpn_list = [a.strip() for a in raw_alpn.split(",") if a.strip()]
        if alpn_list:
            tls["alpn"] = alpn_list

    fp = (p.get("fp") or p.get("fingerprint") or "").strip()
    if fp.lower() == "none":
        fp = ""
    if fp:
        tls["utls"] = {
            "enabled": True,
            "fingerprint": fp,
        }

    sec = (p.get("security") or "tls").strip().lower()
    pbk = (p.get("pbk") or "").strip()
    sid = (p.get("sid") or "").strip()
    if sec == "reality" or pbk:
        if not _valid_reality_pbk(pbk) or not _valid_reality_sid(sid):
            return None
        tls["reality"] = {
            "enabled": True,
            "public_key": pbk,
            "short_id": sid,
        }
        if "utls" not in tls:
            tls["utls"] = {
                "enabled": True,
                "fingerprint": "chrome",
            }

    return {
        "type": "anytls",
        "tag": "proxy",
        "server": addr,
        "server_port": port,
        "password": password,
        "tls": tls,
    }


PARSERS = {
    "vless://": parse_vless,
    "vmess://": parse_vmess,
    "trojan://": parse_trojan,
    "anytls://": parse_anytls,
}


def link_outbound(link, allow_insecure_override=None):
    for scheme, parser in PARSERS.items():
        if link.startswith(scheme):
            try:
                return parser(
                    link, allow_insecure_override=allow_insecure_override
                )
            except Exception:
                return None

    return None


def is_singbox_outbound(outbound):
    return bool(outbound) and outbound.get("type") == "anytls"


def outbound_protocol(outbound):
    if not outbound:
        return ""
    if is_singbox_outbound(outbound):
        return "anytls"
    return str(outbound.get("protocol") or "").strip().lower()


def extract_outbound_endpoint(outbound):
    if not outbound:
        return "", 0, ""

    if is_singbox_outbound(outbound):
        return (
            str(outbound.get("server", "")),
            int(outbound.get("server_port", 0)),
            "tcp",
        )

    ss = outbound.get("streamSettings", {})
    net = ss.get("network", "tcp")
    settings = outbound.get("settings", {})

    if "vnext" in settings and settings["vnext"]:
        entry = settings["vnext"][0]
        return str(entry.get("address", "")), int(entry.get("port", 0)), net
    if "servers" in settings and settings["servers"]:
        entry = settings["servers"][0]
        return str(entry.get("address", "")), int(entry.get("port", 0)), net

    return "", 0, net


def is_blocked_ws_non_443(outbound):
    """
    WebSocket on non-443 ports (e.g., 8443/2053) frequently triggers TLS
    handshake failures on filtered networks. Returns True when blocked.
    """
    if not outbound:
        return False
    _, port, net = extract_outbound_endpoint(outbound)
    return net == "ws" and port != 443


def is_blocked_ir_domain(outbound):
    """
    Proxy servers addressed by .ir hostnames conflict with domestic domain
    bypass rules in clients and often fail DNS resolution cleanly.
    """
    if not outbound:
        return False
    host, _, _ = extract_outbound_endpoint(outbound)
    h = host.strip().rstrip(".").lower()
    return bool(h) and (h == "ir" or h.endswith(".ir"))


def xray_v26_incompat_reason(outbound):
    """
    Detect outbound combinations rejected at startup by Xray v26+:
    - REALITY on transports other than tcp(raw)/xhttp/grpc
    - VLESS without TLS/REALITY or encryption on non-private hosts
    """
    if not outbound or is_singbox_outbound(outbound):
        return ""

    proto = outbound_protocol(outbound)
    ss = outbound.get("streamSettings") or {}
    sec = str(ss.get("security") or "none").strip().lower()
    host, _, net = extract_outbound_endpoint(outbound)

    if sec == "reality" and net not in VALID_REALITY_NETWORKS:
        return "REALITY_UNSUPPORTED_NET"

    if proto == "vless" and sec == "none":
        vnext = (outbound.get("settings") or {}).get("vnext") or []
        enc = "none"
        if vnext and (vnext[0].get("users") or []):
            enc = str(
                vnext[0]["users"][0].get("encryption") or "none"
            ).strip().lower()
        if enc in ("", "none") and not _is_private_or_local_host(host):
            return "VLESS_NO_ENCRYPTION"

    return ""


def describe_link_profile(link):
    outbound = link_outbound(link)
    if not outbound:
        return "unknown", "none", "unknown", "other"

    if is_singbox_outbound(outbound):
        tls_cfg = outbound.get("tls") or {}
        sec = (
            "reality"
            if (tls_cfg.get("reality") or {}).get("enabled")
            else "tls"
        )
        _, port, net = extract_outbound_endpoint(outbound)
        port_bucket = "443" if port == 443 else "other"
        return "anytls", sec, net, port_bucket

    proto = outbound.get("protocol", "unknown")
    ss = outbound.get("streamSettings", {})
    sec = ss.get("security", "none")
    _, port, net = extract_outbound_endpoint(outbound)
    port_bucket = "443" if port == 443 else "other"
    return proto, sec, net, port_bucket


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
            fp = str(obj.get("fp") or "").strip().lower()
            net = _normalize_network(obj.get("net") or "tcp")
            tls = str(obj.get("tls") or "none").strip().lower()
            sni = str(obj.get("sni") or "").strip().lower()
            host = str(obj.get("host") or "").strip().lower()
            path = str(obj.get("path") or "/").strip()
            return (
                f"vmess://{obj.get('add')}:{obj.get('port')}:"
                f"{obj.get('id')}|{net}|{tls}|{sni}|{host}|{path}|fp={fp}"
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
    fp = (p.get("fp") or p.get("fingerprint") or "").strip()
    if fp.lower() == "none":
        fp = ""
    return (
        p.get("security") == "reality"
        or bool(p.get("pbk"))
        or bool(fp)
    )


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
        fp = str(obj.get("fp") or ("chrome" if real else "")).lower()
        rank = _FP_PRIORITY.get(fp, 10) if fp else 100
        return (rank, 0 if real else 1)

    p = parse_params(
        link.split("?", 1)[1].split("#", 1)[0] if "?" in link else ""
    )

    real = p.get("security") == "reality" or bool(p.get("pbk"))
    raw_fp = (p.get("fp") or p.get("fingerprint") or "").strip()
    if raw_fp.lower() == "none":
        raw_fp = ""
    fp = (raw_fp or ("chrome" if real else "")).lower()
    rank = _FP_PRIORITY.get(fp, 10) if fp else 100
    return (rank, 0 if real else 1)


def base_signature(link):
    body = link.split("#", 1)[0].strip()

    if link.startswith("vmess://"):
        try:
            obj = json.loads(b64_decode(body[8:]))
            net = _normalize_network(obj.get("net") or "tcp")
            tls = str(obj.get("tls") or "none").strip().lower()
            sni = str(obj.get("sni") or "").strip().lower()
            host = str(obj.get("host") or "").strip().lower()
            path = str(obj.get("path") or "/").strip()
            return (
                f"vmess://{obj.get('add')}:{obj.get('port')}:"
                f"{obj.get('id')}|{net}|{tls}|{sni}|{host}|{path}"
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
                f"&net={_normalize_network(p.get('type', 'tcp'))}"
            )

        clean = "&".join(
            f"{k}={v}"
            for k, v in sorted(p.items())
            if k not in ("fp", "fingerprint")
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


def deduplicate_by_egress_ip(ranked_nodes):
    """
    Keep only the highest-ranked node per unique egress IP.
    Nodes with empty IP are preserved.
    """
    seen_ips = set()
    kept = []
    removed = []

    for node in ranked_nodes:
        ip = (node.get("ip") or "").strip()
        if not ip:
            kept.append(node)
            continue
        if ip in seen_ips:
            removed.append(node)
        else:
            seen_ips.add(ip)
            kept.append(node)

    return kept, removed


# ============================================================
# PRE-FILTERING & BOUNDED TCP REACHABILITY PRECHECK
# ============================================================

def tcp_probe_endpoint(host, port, timeout=2.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def prefilter_and_tcp_precheck(items, cfg, deadline):
    """
    1. Reject structurally invalid/unsupported links, disallowed protocols,
       WS non-443 links, optional gRPC/.ir links, and Xray v26 incompatible
       outbounds before launching any core.
    2. Deduplicate unique (host, port) TCP endpoints and probe reachability with
       bounded concurrency under the shared monotonic pipeline deadline.
       UDP transports (e.g., kcp) bypass TCP probing.
    """
    started = time.monotonic()
    allow_insecure_override = (
        True if cfg.get("allow_insecure_tls", False) else None
    )
    block_ws_non_443 = bool(cfg.get("block_ws_non_443", True))
    block_grpc = bool(cfg.get("block_grpc", False))
    block_ir_domains = bool(cfg.get("block_ir_domains", False))
    strict_xray_v26 = bool(cfg.get("strict_xray_v26_compat", False))
    allowed_protocols = cfg.get("allowed_protocols")
    tcp_enabled = bool(cfg.get("tcp_precheck", True))
    tcp_timeout = float(cfg.get("tcp_precheck_timeout_s", 2.0))
    tcp_workers = max(1, int(cfg.get("tcp_precheck_workers", 128)))

    pre_unsupported = 0
    proto_filtered = 0
    ws_non_443_filtered = 0
    grpc_filtered = 0
    ir_domain_filtered = 0
    xray_incompat_filtered = 0
    skipped_udp = 0
    staged = []
    unique_endpoints = []
    seen_endpoints = set()

    for item in items:
        outbound = link_outbound(
            item["raw"], allow_insecure_override=allow_insecure_override
        )
        if outbound is None:
            pre_unsupported += 1
            continue

        if allowed_protocols and outbound_protocol(outbound) not in allowed_protocols:
            proto_filtered += 1
            continue

        if block_ws_non_443 and is_blocked_ws_non_443(outbound):
            ws_non_443_filtered += 1
            continue

        host, port, net = extract_outbound_endpoint(outbound)
        if block_grpc and net == "grpc":
            grpc_filtered += 1
            continue

        if block_ir_domains and is_blocked_ir_domain(outbound):
            ir_domain_filtered += 1
            continue

        if strict_xray_v26 and xray_v26_incompat_reason(outbound):
            xray_incompat_filtered += 1
            continue

        if not tcp_enabled or net in UDP_NETWORKS:
            if tcp_enabled and net in UDP_NETWORKS:
                skipped_udp += 1
            staged.append((item, None))
            continue

        ep = (host, port)
        staged.append((item, ep))
        if ep not in seen_endpoints:
            seen_endpoints.add(ep)
            unique_endpoints.append(ep)

    if not tcp_enabled or not unique_endpoints:
        return [it for it, _ in staged], {
            "pre_unsupported": pre_unsupported,
            "proto_filtered": proto_filtered,
            "ws_non_443_filtered": ws_non_443_filtered,
            "grpc_filtered": grpc_filtered,
            "ir_domain_filtered": ir_domain_filtered,
            "xray_incompat_filtered": xray_incompat_filtered,
            "tcp_enabled": tcp_enabled,
            "unique_endpoints": len(unique_endpoints),
            "reachable_endpoints": len(unique_endpoints),
            "tcp_dropped": 0,
            "skipped_udp": skipped_udp,
            "duration_s": round(time.monotonic() - started, 2),
        }

    reachable_map = {}
    ep_iter = iter(unique_endpoints)
    workers = min(tcp_workers, len(unique_endpoints))
    pool = ThreadPoolExecutor(max_workers=workers)
    pending = {}
    in_flight_at_deadline = 0

    def submit_next():
        if time.monotonic() >= deadline:
            return False
        try:
            ep = next(ep_iter)
        except StopIteration:
            return False
        fut = pool.submit(tcp_probe_endpoint, ep[0], ep[1], tcp_timeout)
        pending[fut] = ep
        return True

    try:
        for _ in range(workers):
            if not submit_next():
                break

        while pending:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            done_set, _ = concurrent.futures.wait(
                list(pending.keys()),
                timeout=min(remaining, 0.5),
                return_when=concurrent.futures.FIRST_COMPLETED,
            )
            for fut in done_set:
                ep = pending.pop(fut)
                try:
                    reachable_map[ep] = bool(fut.result())
                except Exception:
                    reachable_map[ep] = False
                if time.monotonic() < deadline:
                    submit_next()

        if pending:
            for fut in list(pending.keys()):
                if fut.done():
                    ep = pending.pop(fut)
                    try:
                        reachable_map[ep] = bool(fut.result())
                    except Exception:
                        reachable_map[ep] = False
                elif fut.cancel():
                    pending.pop(fut, None)
            in_flight_at_deadline = len(pending)
    finally:
        pool.shutdown(
            wait=(in_flight_at_deadline == 0),
            cancel_futures=True,
        )

    kept_items = []
    tcp_dropped = 0
    for item, ep in staged:
        if ep is None or reachable_map.get(ep, False):
            kept_items.append(item)
        else:
            tcp_dropped += 1

    reachable_ep_count = sum(1 for ok in reachable_map.values() if ok)

    return kept_items, {
        "pre_unsupported": pre_unsupported,
        "proto_filtered": proto_filtered,
        "ws_non_443_filtered": ws_non_443_filtered,
        "grpc_filtered": grpc_filtered,
        "ir_domain_filtered": ir_domain_filtered,
        "xray_incompat_filtered": xray_incompat_filtered,
        "tcp_enabled": True,
        "unique_endpoints": len(unique_endpoints),
        "reachable_endpoints": reachable_ep_count,
        "tcp_dropped": tcp_dropped,
        "skipped_udp": skipped_udp,
        "duration_s": round(time.monotonic() - started, 2),
    }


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
    if not re.search(r"(vless|vmess|trojan|anytls)://", content):
        try:
            decoded = b64_decode("".join(content.split()))
            if re.search(r"(vless|vmess|trojan|anytls)://", decoded):
                content = decoded
        except Exception:
            pass

    return [
        line.strip()
        for line in re.split(r"\r?\n", content)
        if line.strip().startswith(SCHEMES)
    ]


def _format_download_error(exc):
    if isinstance(exc, urllib.error.HTTPError):
        return f"HTTP {exc.code}"
    if isinstance(exc, urllib.error.URLError):
        return f"URL_ERR ({str(exc.reason)[:30]})"
    return type(exc).__name__


def collect_items(urls, require_fp=True, require_fp_anytls=False):
    contents = {}
    errors = {}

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
                short_err = _format_download_error(error)
                errors[url] = short_err
                tprint(f"[!] Download failed: {url} ({short_err})")

    seen = set()
    items = []
    stats = []

    for url in urls:
        if url not in contents:
            stats.append({
                "url": url,
                "status": errors.get(url, "DOWNLOAD_ERROR"),
                "fetched": 0,
                "unique": 0,
                "alive": 0,
                "gemini": 0,
                "final": 0,
                "no_fp": 0,
            })
            continue

        links = content_to_links(contents[url])
        st = {
            "url": url,
            "status": "OK",
            "fetched": len(links),
            "unique": 0,
            "alive": 0,
            "gemini": 0,
            "final": 0,
            "no_fp": 0,
        }
        stats.append(st)

        for raw in links:
            sig = dedup_signature(raw)
            if sig in seen:
                continue
            seen.add(sig)

            needs_fp = (
                require_fp_anytls
                if raw.startswith("anytls://")
                else require_fp
            )
            if needs_fp and not link_has_fp(raw):
                st["no_fp"] += 1
                continue

            items.append({
                "raw": raw,
                "sub": url,
                "name": link_remark(raw, f"node_{len(items) + 1}"),
            })

    before = len(items)
    items = deduplicate_by_fp_priority(items)

    unique_by_sub = Counter(item["sub"] for item in items)
    for st in stats:
        st["unique"] = unique_by_sub.get(st["url"], 0)

    if before > len(items):
        tprint(
            f"[i] Fingerprint dedup removed {before - len(items)} configs"
        )

    return items, stats


def load_local_configs(path, require_fp=True, require_fp_anytls=False):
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

        needs_fp = (
            require_fp_anytls
            if raw.startswith("anytls://")
            else require_fp
        )
        if needs_fp and not link_has_fp(raw):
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
        "status": "OK",
        "fetched": len(links),
        "unique": len(items),
        "alive": 0,
        "gemini": 0,
        "final": 0,
        "no_fp": no_fp,
    }]


# ============================================================
# PROCESS & TCP PORT READINESS PROBE
# ============================================================

def _process_exited(proc):
    if proc is None:
        return False
    rc = proc.poll()
    return isinstance(rc, int)


def _read_stderr_snippet(err_path, max_len=140):
    if not err_path or not os.path.isfile(err_path):
        return ""
    try:
        with open(err_path, "r", encoding="utf-8", errors="ignore") as f:
            raw = f.read(4096)
    except OSError:
        return ""

    cleaned_lines = []
    for line in raw.splitlines():
        clean = line.strip()
        if not clean:
            continue
        if clean.startswith("Xray ") or clean.startswith("A unified platform"):
            continue
        low = clean.lower()
        if "is deprecated" in low or "not recommended for using" in low:
            continue
        clean = re.sub(
            r"^\d{4}/\d{2}/\d{2}\s+\d{2}:\d{2}:\d{2}(\.\d+)?\s*", "", clean
        )
        clean = re.sub(r"\[[^\]]+\]\s*", "", clean).strip()
        if clean:
            cleaned_lines.append(clean)

    def _trim_chain(text):
        if " > " in text:
            parts = [p.strip() for p in text.split(" > ") if p.strip()]
            if parts:
                tail = " > ".join(parts[-2:])
                return tail[-max_len:] if len(tail) > max_len else tail
        return text[-max_len:] if len(text) > max_len else text

    for line in cleaned_lines:
        low = line.lower()
        if any(
            kw in low
            for kw in (
                "fatal", "failed", "error", "invalid",
                "panic", "unknown", "cannot",
            )
        ):
            return _trim_chain(line)

    return _trim_chain(cleaned_lines[0]) if cleaned_lines else ""


def wait_for_port(
    port, timeout=4.0, host="127.0.0.1", poll_interval=0.1, proc=None
):
    """
    Poll local TCP port until it accepts connections or timeout expires.
    Fails fast if the child process exits before the port becomes ready.
    """
    deadline = time.monotonic() + float(timeout)

    while time.monotonic() < deadline:
        if _process_exited(proc):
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


def start_xray(xray_path, cfg_path, port, timeout=4.0, err_path=None):
    err_file = None
    try:
        if err_path:
            err_file = open(err_path, "wb")
            stdout_target = err_file
            stderr_target = subprocess.STDOUT
        else:
            stdout_target = subprocess.DEVNULL
            stderr_target = subprocess.DEVNULL

        proc = subprocess.Popen(
            [xray_path, "run", "-c", cfg_path],
            stdout=stdout_target,
            stderr=stderr_target,
        )
    finally:
        if err_file is not None:
            try:
                err_file.close()
            except OSError:
                pass

    if not wait_for_port(port, timeout=timeout, proc=proc):
        exited = _process_exited(proc)
        if not exited:
            proc.kill()
        try:
            proc.wait(timeout=2)
        except Exception:
            pass

        snippet = _read_stderr_snippet(err_path)
        if exited:
            raise XrayStartError("XRAY_CONFIG_ERROR", snippet)
        raise XrayStartError(
            "XRAY_PORT_TIMEOUT",
            snippet or "XRAY_PORT_NOT_READY",
        )

    return proc


def build_singbox_config(port, outbound):
    return {
        "log": {"level": "error"},
        "dns": {
            "servers": [
                {"type": "local", "tag": "dns-local"},
            ]
        },
        "inbounds": [{
            "type": "socks",
            "tag": "socks-in",
            "listen": "127.0.0.1",
            "listen_port": port,
        }],
        "outbounds": [
            outbound,
            {"type": "direct", "tag": "direct"},
        ],
        "route": {
            "final": "proxy",
            "default_domain_resolver": "dns-local",
        },
    }


def start_singbox(singbox_path, cfg_path, port, timeout=4.0, err_path=None):
    err_file = None
    try:
        if err_path:
            err_file = open(err_path, "wb")
            stdout_target = err_file
            stderr_target = subprocess.STDOUT
        else:
            stdout_target = subprocess.DEVNULL
            stderr_target = subprocess.DEVNULL

        proc = subprocess.Popen(
            [singbox_path, "run", "-c", cfg_path],
            stdout=stdout_target,
            stderr=stderr_target,
        )
    finally:
        if err_file is not None:
            try:
                err_file.close()
            except OSError:
                pass

    if not wait_for_port(port, timeout=timeout, proc=proc):
        exited = _process_exited(proc)
        if not exited:
            proc.kill()
        try:
            proc.wait(timeout=2)
        except Exception:
            pass

        snippet = _read_stderr_snippet(err_path)
        if exited:
            raise XrayStartError("SINGBOX_CONFIG_ERROR", snippet)
        raise XrayStartError(
            "SINGBOX_PORT_TIMEOUT",
            snippet or "SINGBOX_PORT_NOT_READY",
        )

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
        "--connect-timeout", str(min(3.0, float(timeout))),
        "-m", str(timeout),
        "--socks5-hostname", f"127.0.0.1:{port}",
        "https://www.cloudflare.com/cdn-cgi/trace",
    ], timeout)

    if rc != 0:
        return False, "", ""

    country, ip = parse_cloudflare_trace(trace)
    return bool(country), country, ip


# ============================================================
# MULTI-SAMPLE LATENCY ENGINE (WITH FAIL-FAST)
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
    max_jitter_ms=None,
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
    elif (
        max_jitter_ms is not None
        and float(max_jitter_ms) > 0.0
        and jitter_val > float(max_jitter_ms)
    ):
        reject_reason = "HIGH_JITTER"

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
        int(cfg.get("latency_min_success", cfg.get("ping_min_success", 4))),
    )
    timeout_s = float(
        cfg.get("latency_timeout_s", cfg.get("ping_sample_timeout_s", 4.0))
    )
    connect_timeout_s = float(
        cfg.get("latency_connect_timeout_s", min(2.5, timeout_s))
    )
    interval_s = max(
        0.0,
        float(cfg.get("latency_interval_s", cfg.get("ping_interval_s", 0.2))),
    )
    max_latency_ms = float(cfg.get("max_latency_ms", 5000.0))
    max_p95_ms = float(
        cfg.get("latency_max_p95_ms", cfg.get("ping_p95_max_ms", 8000.0))
    )
    max_jitter_ms = cfg.get("max_jitter_ms", None)
    fail_fast = bool(cfg.get("fail_fast_latency", True))

    samples = []
    trace_records = []
    probe_timeouts = 0
    probe_conn_errors = 0
    probes_run = 0

    for index in range(count):
        probes_run += 1
        rc, output = curl_run([
            "-s",
            "--connect-timeout", str(connect_timeout_s),
            "-m", str(timeout_s),
            "--socks5-hostname", f"127.0.0.1:{port}",
            "-w", f"{TRACE_TIME_MARKER}%{{time_total}}",
            "https://www.cloudflare.com/cdn-cgi/trace",
        ], timeout_s)

        if rc == 28:
            probe_timeouts += 1
        elif rc != 0:
            probe_conn_errors += 1
        else:
            body, time_str = _parse_latency_probe_output(output)
            try:
                elapsed_ms = float(time_str) * 1000.0
                if elapsed_ms > 0.0:
                    samples.append(elapsed_ms)
                    if body:
                        loc, ip = parse_cloudflare_trace(body)
                        if loc or ip:
                            trace_records.append((loc, ip))
                else:
                    probe_conn_errors += 1
            except ValueError:
                probe_conn_errors += 1

        remaining_probes = count - (index + 1)
        if fail_fast and (len(samples) + remaining_probes < minimum):
            break

        if index < count - 1 and interval_s > 0.0:
            time.sleep(interval_s)

    stats = compute_latency_stats(
        samples=samples,
        total_samples=count,
        min_success=minimum,
        max_latency_ms=max_latency_ms,
        max_p95_ms=max_p95_ms,
        max_jitter_ms=max_jitter_ms,
    )

    if stats["reject_reason"] == "PING_FAILURE":
        if probe_timeouts > 0 and probe_timeouts >= probe_conn_errors:
            stats["reject_reason"] = "PING_TIMEOUT"
        elif probe_conn_errors > 0:
            stats["reject_reason"] = "PING_CONN_ERROR"

    dominant_loc, dominant_ip = resolve_dominant_country_ip(trace_records)
    stats["trace_records"] = trace_records
    stats["dominant_loc"] = dominant_loc
    stats["dominant_ip"] = dominant_ip
    stats["probe_timeouts"] = probe_timeouts
    stats["probe_conn_errors"] = probe_conn_errors
    stats["probes_run"] = probes_run
    return stats


# ============================================================
# QUALITY & THROUGHPUT BATTERY + SUSTAINED STABILITY RE-CHECK
# ============================================================

def quality_battery(port, q, workdir, metrics_out=None):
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

    # 2. Download + real throughput capture
    want = q["dl_bytes"]
    rc, output = curl_run([
        "-s",
        "-m", str(q["dl_max"]),
        *socks,
        "-o", devnull,
        "-w", "%{size_download} %{speed_download}",
        "--speed-limit", str(q["dl_min_bps"]),
        "--speed-time", str(q["dl_stall"]),
        f"https://speed.cloudflare.com/__down?bytes={want}",
    ], q["dl_max"])

    parts = output.strip().split()
    try:
        received = int(float(parts[0])) if parts else 0
    except ValueError:
        received = 0
    try:
        dl_bps = float(parts[1]) if len(parts) > 1 else 0.0
    except ValueError:
        dl_bps = 0.0

    if metrics_out is not None:
        metrics_out["dl_mbps"] = (
            round((dl_bps * 8.0) / 1_000_000.0, 2) if dl_bps > 0.0 else 0.0
        )

    if rc != 0 or received < want * 0.98:
        return False, "dl"

    # 3. Upload + throughput capture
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
        "-w", "%{http_code} %{speed_upload}",
        "--data-binary", f"@{upload_file}",
        "-H", "Content-Type: application/octet-stream",
        "https://speed.cloudflare.com/__up",
    ], q["up_max"])

    up_parts = output.strip().split()
    http_code = up_parts[0] if up_parts else ""
    try:
        up_bps = float(up_parts[1]) if len(up_parts) > 1 else 0.0
    except ValueError:
        up_bps = 0.0

    if metrics_out is not None:
        metrics_out["up_mbps"] = (
            round((up_bps * 8.0) / 1_000_000.0, 2) if up_bps > 0.0 else 0.0
        )

    if rc != 0 or http_code != "200":
        return False, "up"

    return True, ""


def sustained_stability_check(port, cfg):
    """
    Secondary stability confirmation run ONLY on nodes that already passed
    Gemini/IR and quality battery. Catches flaky nodes that stall or drop
    shortly after initial connection.
    """
    scfg = cfg.get("sustained") or {}
    if not scfg.get("enabled", False):
        return True, ""

    delay_s = max(0.0, float(scfg.get("delay_s", 2.0)))
    probes = max(1, int(scfg.get("probes", 3)))
    min_ok = max(1, int(scfg.get("min_success", 3)))
    timeout_s = max(1.0, float(scfg.get("timeout_s", 4.0)))
    max_p95_ms = float(cfg.get("latency_max_p95_ms", 8000.0))

    if delay_s > 0.0:
        time.sleep(delay_s)

    ok_samples = []
    for idx in range(probes):
        rc, output = curl_run([
            "-s",
            "--connect-timeout", str(min(2.5, timeout_s)),
            "-m", str(timeout_s),
            "--socks5-hostname", f"127.0.0.1:{port}",
            "-w", f"{TRACE_TIME_MARKER}%{{time_total}}",
            "https://www.cloudflare.com/cdn-cgi/trace",
        ], timeout_s)

        if rc == 0:
            _, time_str = _parse_latency_probe_output(output)
            try:
                elapsed_ms = float(time_str) * 1000.0
                if elapsed_ms > 0.0:
                    ok_samples.append(elapsed_ms)
            except ValueError:
                pass

        remaining = probes - (idx + 1)
        if len(ok_samples) + remaining < min_ok:
            return False, "drop"

        if idx < probes - 1:
            time.sleep(0.25)

    if len(ok_samples) < min_ok:
        return False, "drop"

    if max(ok_samples) > max_p95_ms:
        return False, "spike"

    return True, ""


# ============================================================
# QUALITY SCORING & COMPOSITE THROUGHPUT RANKING
# ============================================================

def calculate_quality_score(result):
    """
    Exact quality score formula (0-100, rounded to 2 decimal places):
        40/(1+median/500) + 25/(1+p95/800) + 20/(1+jitter/100) + 15*success_rate

    Quality battery and sustained check are intentionally excluded from this
    formula and act strictly as independent eligibility gates.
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


def calculate_rank_score(result):
    """
    Composite ranking score (0-100) combining base latency/stability score
    (60%) with real measured download throughput (40% via saturation curve).
    Falls back to base quality_score when download speed was not measured.
    """
    base = float(result.get("quality_score", 0.0) or 0.0)
    dl_mbps = max(0.0, float(result.get("dl_mbps", 0.0) or 0.0))
    if dl_mbps <= 0.0:
        return base

    speed_score = 100.0 * (dl_mbps / (dl_mbps + 10.0))
    return round(0.60 * base + 0.40 * speed_score, 2)


def rank_results(results):
    """
    Rank nodes by (-rank_score, median_ping, p95_ping).
    Falls back to quality_score when rank_score is absent.
    """
    return sorted(
        results,
        key=lambda r: (
            -float(r.get("rank_score", r.get("quality_score", 0.0))),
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
    """
    Validate Gemini redirect destination using strict hostname & path checks.
    Rejects Google CAPTCHA/bot-block (/sorry), support.google.com, and
    arbitrary third-party hosts.
    """
    raw = (location or "").strip()
    if not raw:
        return False

    parsed = urllib.parse.urlparse(raw)
    path_lower = (parsed.path or "").lower()

    if any(frag in path_lower for frag in BLOCKED_REDIRECT_PATH_FRAGMENTS):
        return False

    if not parsed.scheme and raw.startswith("/") and not raw.startswith("//"):
        return True

    if parsed.scheme.lower() not in ("http", "https"):
        return False

    host = (parsed.hostname or "").lower()
    if not host or host == "support.google.com":
        return False

    return host in ALLOWED_GEMINI_REDIRECT_HOSTS


def gemini_check(port, cfg):
    socks = ["--socks5-hostname", f"127.0.0.1:{port}"]

    retries = max(
        0,
        int(cfg.get("gemini_retries", cfg.get("gemini_retry", 1))),
    )
    retry_delay = max(0.0, float(cfg.get("gemini_retry_delay_s", 1.0)))
    timeout_s = float(cfg.get("gemini_timeout_s", 8.0))
    allowed_countries = cfg.get("allowed_countries", DEFAULT_ALLOWED)

    last_status = "GEMINI_BLOCKED"
    last_google_loc = ""

    for attempt in range(retries + 1):
        command = [
            "-s",
            "-i",
            "--connect-timeout", str(min(4.0, timeout_s)),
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

        # 2. Definitive geo-block / Google country signals -> NO retry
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

        if blocked or not geo_ok:
            return False, "GEMINI_BLOCKED", google_loc

        # 3. Definitive redirect -> NO retry
        if code in REDIRECT_HTTP_CODES:
            if rc == 0 and is_valid_gemini_redirect(location):
                return True, "PASS_GEMINI", google_loc
            return False, "GEMINI_BLOCKED", google_loc

        # 4. Transient transport error -> retry
        if rc != 0:
            last_status = (
                "GEMINI_TIMEOUT" if rc == 28 else f"GEMINI_NET_ERR_{rc}"
            )
            if attempt < retries:
                if retry_delay > 0:
                    time.sleep(retry_delay)
                continue
            return False, last_status, last_google_loc

        # 5. Definitive HTTP 200 evaluation
        if code == "200" and len(body) > MIN_GEMINI_HTML_LEN:
            return True, "PASS_GEMINI", google_loc

        return False, "GEMINI_BLOCKED", google_loc

    return False, last_status, last_google_loc


# ============================================================
# SINGLE NODE TEST
# ============================================================

def test_config(xray_path, item, cfg, workdir, singbox_path=None):
    idx = worker_index()
    port = cfg["base_port"] + idx

    allow_insecure_override = (
        True if cfg.get("allow_insecure_tls", False) else None
    )
    outbound = link_outbound(
        item["raw"], allow_insecure_override=allow_insecure_override
    )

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
        "probe_conn_errors": 0,
        "probes_run": 0,
        "samples": [],
        "gemini": False,
        "google_loc": "",
        "quality_ok": True,
        "q_fail": "",
        "dl_mbps": 0.0,
        "up_mbps": 0.0,
        "sustained_ok": True,
        "s_fail": "",
        "quality_score": 0.0,
        "rank_score": 0.0,
        "xray_error": "",
    }

    if outbound is None:
        result["status"] = "UNSUPPORTED"
        return result

    allowed_protocols = cfg.get("allowed_protocols")
    if allowed_protocols and outbound_protocol(outbound) not in allowed_protocols:
        result["status"] = "PROTO_FILTERED"
        return result

    use_singbox = is_singbox_outbound(outbound)
    if use_singbox and not singbox_path:
        result["status"] = "SINGBOX_NOT_FOUND"
        return result

    if cfg.get("block_ws_non_443", True) and is_blocked_ws_non_443(outbound):
        result["status"] = "WS_NON_443"
        return result

    _, _, net = extract_outbound_endpoint(outbound)
    if cfg.get("block_grpc", False) and net == "grpc":
        result["status"] = "GRPC_BLOCKED"
        return result

    if cfg.get("block_ir_domains", False) and is_blocked_ir_domain(outbound):
        result["status"] = "IR_DOMAIN_BLOCKED"
        return result

    if cfg.get("strict_xray_v26_compat", False) and not use_singbox:
        incompat_reason = xray_v26_incompat_reason(outbound)
        if incompat_reason:
            result["status"] = incompat_reason
            return result

    core_tag = "sb" if use_singbox else "xray"
    cfg_path = os.path.join(workdir, f"{core_tag}_w{idx}.json")
    err_path = os.path.join(workdir, f"{core_tag}_w{idx}.err")

    if use_singbox:
        core_config = build_singbox_config(port, outbound)
    else:
        if (
            cfg.get("strict_xray_v26_compat", False)
            and not cfg.get("allow_insecure_tls", False)
        ):
            tls_cfg = (outbound.get("streamSettings") or {}).get("tlsSettings")
            if isinstance(tls_cfg, dict):
                tls_cfg.pop("allowInsecure", None)

        core_config = {
            "log": {"loglevel": "error"},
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
            json.dump(core_config, f)

        if use_singbox:
            proc = start_singbox(
                singbox_path,
                cfg_path,
                port,
                timeout=cfg.get("xray_ready_timeout_s", 4.0),
                err_path=err_path,
            )
        else:
            proc = start_xray(
                xray_path,
                cfg_path,
                port,
                timeout=cfg.get("xray_ready_timeout_s", 4.0),
                err_path=err_path,
            )

        # Multi-sample latency & stability
        latency = measure_latency(port, cfg)
        result.update({
            "samples": latency["samples"],
            "latency_samples_ok": latency["latency_samples_ok"],
            "latency_samples_total": latency["latency_samples_total"],
            "probe_timeouts": latency.get("probe_timeouts", 0),
            "probe_conn_errors": latency.get("probe_conn_errors", 0),
            "probes_run": latency.get("probes_run", 0),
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

        # Country and egress IP: dominant mode from trace probes, fallback to trace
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

        # Iran exception: must pass quality battery + sustained check (and GreyNoise)
        if country == "IR":
            result["status"] = "PASS_IRAN"

            if cfg["quality"]["enabled"]:
                q_metrics = {}
                q_ok, reason = quality_battery(
                    port, cfg["quality"], workdir, metrics_out=q_metrics
                )
                result["quality_ok"] = q_ok
                result["q_fail"] = reason
                result["dl_mbps"] = q_metrics.get("dl_mbps", 0.0)
                result["up_mbps"] = q_metrics.get("up_mbps", 0.0)
                if not q_ok:
                    result["status"] = "IRAN_QFAIL"

            if result["quality_ok"]:
                s_ok, s_reason = sustained_stability_check(port, cfg)
                result["sustained_ok"] = s_ok
                result["s_fail"] = s_reason
                if not s_ok:
                    result["status"] = "IRAN_SUSTAIN_FAIL"

            result["quality_score"] = calculate_quality_score(result)
            result["rank_score"] = calculate_rank_score(result)
            return result

        if country not in cfg["allowed_countries"]:
            result["status"] = "OTHER_COUNTRY"
            return result

        # Gemini deep check with selective retry
        gemini_ok, status, google_loc = gemini_check(port, cfg)
        result["gemini"] = gemini_ok
        result["google_loc"] = google_loc
        result["status"] = status

        # Independent quality battery & sustained re-check eligibility gates
        candidate_for_sub = gemini_ok or cfg["include_alive_no_gemini"]

        if cfg["quality"]["enabled"] and candidate_for_sub:
            q_metrics = {}
            q_ok, reason = quality_battery(
                port, cfg["quality"], workdir, metrics_out=q_metrics
            )
            result["quality_ok"] = q_ok
            result["q_fail"] = reason
            result["dl_mbps"] = q_metrics.get("dl_mbps", 0.0)
            result["up_mbps"] = q_metrics.get("up_mbps", 0.0)

            if not q_ok:
                result["status"] = (
                    "GEMINI_QFAIL" if gemini_ok else "ALIVE_QFAIL"
                )

        if result["quality_ok"] and candidate_for_sub:
            s_ok, s_reason = sustained_stability_check(port, cfg)
            result["sustained_ok"] = s_ok
            result["s_fail"] = s_reason
            if not s_ok:
                result["status"] = (
                    "GEMINI_SUSTAIN_FAIL" if gemini_ok else "ALIVE_SUSTAIN_FAIL"
                )

        result["quality_score"] = calculate_quality_score(result)
        result["rank_score"] = calculate_rank_score(result)
        return result

    except XrayStartError as exc:
        result["status"] = exc.status
        result["xray_error"] = exc.detail
        return result

    except Exception as exc:
        err_text = str(exc)
        if "SINGBOX_PORT_NOT_READY" in err_text:
            result["status"] = "SINGBOX_PORT_TIMEOUT"
        elif "XRAY_PORT_NOT_READY" in err_text:
            result["status"] = "XRAY_PORT_TIMEOUT"
        else:
            result["status"] = "ERROR"
        return result

    finally:
        if proc is not None:
            if not _process_exited(proc):
                proc.kill()
            try:
                proc.wait(timeout=3)
            except Exception:
                pass

        for temp_path in (cfg_path, err_path):
            try:
                os.remove(temp_path)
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
                "sustained_ok": False,
                "status": "ERROR",
                "quality_score": 0.0,
                "rank_score": 0.0,
                "dl_mbps": 0.0,
                "up_mbps": 0.0,
                "q_fail": "",
                "s_fail": "",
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
            for future in list(pending.keys()):
                if future.done():
                    collect_future(future)
                elif future.cancel():
                    pending.pop(future, None)
                    cancelled += 1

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
            wait=(in_flight_at_deadline_check(in_flight_timeout)),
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


def in_flight_at_deadline_check(in_flight_timeout):
    return in_flight_timeout == 0


# ============================================================
# GREYNOISE
# ============================================================

def extract_candidate_ips(result):
    ips = set()

    egress = result.get("ip", "")
    if egress and re.match(r"^\d+\.\d+\.\d+\.\d+$", egress):
        ips.add(egress)

    match = re.search(
        r"@([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)(?::|/|\?|#|$)",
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
# ELIGIBILITY, GROUPING, POST-FILTERING & SUBSCRIPTION ASSEMBLY
# ============================================================

def categorize_and_rank_results(results, cfg):
    allowed_countries = cfg.get("allowed_countries", DEFAULT_ALLOWED)

    gemini_ok = [
        r for r in results
        if r.get("gemini")
        and r.get("quality_ok")
        and r.get("sustained_ok", True)
        and r.get("status") == "PASS_GEMINI"
    ]

    iran_ok = [
        r for r in results
        if r.get("loc") == "IR"
        and r.get("alive")
        and r.get("quality_ok")
        and r.get("sustained_ok", True)
        and r.get("status") == "PASS_IRAN"
    ]

    alive_only = [
        r for r in results
        if r.get("alive")
        and not r.get("gemini")
        and r.get("loc") in allowed_countries
        and r.get("loc") != "IR"
        and r.get("quality_ok")
        and r.get("sustained_ok", True)
    ]

    return (
        rank_results(gemini_ok),
        rank_results(iran_ok),
        rank_results(alive_only),
    )


def refine_ranked_groups(gemini_ok, iran_ok, alive_only, cfg):
    """
    Apply optional min_quality_score floor and egress IP deduplication.
    Only counts rejections for groups that are actually eligible for the final
    subscription (alive_only counts only when include_alive_no_gemini=True).
    """
    min_score = float(cfg.get("min_quality_score", 0.0) or 0.0)
    dedup_ip = bool(cfg.get("dedup_egress_ip", True))
    include_alive = bool(cfg.get("include_alive_no_gemini", False))

    low_score_removed = 0

    if min_score > 0.0:
        gem_kept = [
            r for r in gemini_ok
            if float(r.get("quality_score", 0.0)) >= min_score
        ]
        low_score_removed += len(gemini_ok) - len(gem_kept)
        gemini_ok = gem_kept

        if include_alive:
            alive_kept = [
                r for r in alive_only
                if float(r.get("quality_score", 0.0)) >= min_score
            ]
            low_score_removed += len(alive_only) - len(alive_kept)
            alive_only = alive_kept

    ip_dup_removed = 0
    if dedup_ip:
        gemini_ok, gem_dup = deduplicate_by_egress_ip(gemini_ok)
        iran_ok, ir_dup = deduplicate_by_egress_ip(iran_ok)
        ip_dup_removed += len(gem_dup) + len(ir_dup)

        if include_alive:
            alive_only, al_dup = deduplicate_by_egress_ip(alive_only)
            ip_dup_removed += len(al_dup)

    return gemini_ok, iran_ok, alive_only, {
        "low_score_rejects": low_score_removed,
        "egress_ip_dedup": ip_dup_removed,
    }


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

    # Iran nodes are always preserved when eligible (quality + sustained + GreyNoise),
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
    if url.startswith("local:"):
        return url[:42]

    match = re.search(r"github(?:usercontent)?\.com/([^/]+)/", url)
    if match:
        owner = match.group(1) + "/"
    else:
        parsed = urllib.parse.urlparse(url)
        host = (parsed.hostname or "").replace("www.", "")
        owner = (host + "/") if host else ""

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
    refine_stats=None,
    pre_stats=None,
):
    refine_stats = refine_stats or {}
    pre_stats = pre_stats or {}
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
    sustained_rejects = sum(
        1 for r in results
        if r.get("alive")
        and r.get("quality_ok")
        and not r.get("sustained_ok", True)
    )

    status_counts = Counter(r.get("status", "UNKNOWN") for r in results)

    qfail_reasons = Counter(
        r.get("q_fail") or "unknown"
        for r in results
        if r.get("alive") and not r.get("quality_ok")
    )

    sfail_reasons = Counter(
        r.get("s_fail") or "unknown"
        for r in results
        if r.get("alive")
        and r.get("quality_ok")
        and not r.get("sustained_ok", True)
    )

    xray_errors = Counter(
        r.get("xray_error")
        for r in results
        if r.get("xray_error")
    )

    # True timeouts only (excludes config errors and PING_CONN_ERROR)
    true_timeout_nodes = sum(
        1 for r in results
        if r.get("status") in (
            "XRAY_PORT_TIMEOUT",
            "SINGBOX_PORT_TIMEOUT",
            "PING_TIMEOUT",
            "GEMINI_TIMEOUT",
        )
    )
    in_flight_timeout = int(sched_stats.get("in_flight_timeout", 0))
    cancelled = int(sched_stats.get("cancelled", 0))
    unsubmitted = int(sched_stats.get("unsubmitted", 0))
    budget_exhausted = bool(sched_stats.get("budget_exhausted", False))

    valid_latency = [
        r for r in results
        if float(r.get("median_ping", r.get("median", 0.0)) or 0.0) > 0.0
    ]

    gemini_dl = [
        float(r.get("dl_mbps", 0.0))
        for r in gemini_ok
        if float(r.get("dl_mbps", 0.0) or 0.0) > 0.0
    ]

    final_nodes = (
        list(gemini_ok)
        + list(iran_ok)
        + (list(alive_only) if cfg.get("include_alive_no_gemini", False) else [])
    )
    profile_counts = Counter(
        describe_link_profile(n["raw"])
        for n in final_nodes
        if n.get("raw")
    )

    elapsed_s = max(0.0, time.monotonic() - started_mono)
    budget_min = float(cfg.get("runtime_budget_min", 90.0))
    budget_s = max(budget_min * 60.0, 1e-6)
    elapsed_min = round(elapsed_s / 60.0, 2)
    budget_pct = round(min(100.0, (elapsed_s / budget_s) * 100.0), 1)

    return {
        "pre_unsupported": int(pre_stats.get("pre_unsupported", 0)),
        "proto_filtered": int(pre_stats.get("proto_filtered", 0)),
        "ws_non_443_filtered": int(pre_stats.get("ws_non_443_filtered", 0)),
        "grpc_filtered": int(pre_stats.get("grpc_filtered", 0)),
        "ir_domain_filtered": int(pre_stats.get("ir_domain_filtered", 0)),
        "xray_incompat_filtered": int(
            pre_stats.get("xray_incompat_filtered", 0)
        ),
        "tcp_dropped": int(pre_stats.get("tcp_dropped", 0)),
        "tcp_unique_endpoints": int(pre_stats.get("unique_endpoints", 0)),
        "tcp_reachable_endpoints": int(pre_stats.get("reachable_endpoints", 0)),
        "tcp_duration_s": float(pre_stats.get("duration_s", 0.0)),
        "tested": len(results),
        "alive": alive_count,
        "allowed_country": allowed_country_count,
        "iran_alive": iran_alive_count,
        "raw_gemini": raw_gemini,
        "quality_rejects": quality_rejects,
        "sustained_rejects": sustained_rejects,
        "low_score_rejects": int(refine_stats.get("low_score_rejects", 0)),
        "egress_ip_dedup": int(refine_stats.get("egress_ip_dedup", 0)),
        "gn_excluded": len(gn_excluded),
        "in_sub": len(final_links),
        "final_gemini": len(gemini_ok),
        "final_iran": len(iran_ok),
        "final_alive_only": (
            len(alive_only) if cfg.get("include_alive_no_gemini", False) else 0
        ),
        "timeouts": true_timeout_nodes + in_flight_timeout,
        "xray_config_errors": status_counts.get("XRAY_CONFIG_ERROR", 0),
        "xray_port_timeouts": status_counts.get("XRAY_PORT_TIMEOUT", 0),
        "singbox_config_errors": status_counts.get("SINGBOX_CONFIG_ERROR", 0),
        "singbox_port_timeouts": status_counts.get("SINGBOX_PORT_TIMEOUT", 0),
        "ping_timeouts": status_counts.get("PING_TIMEOUT", 0),
        "ping_conn_errors": status_counts.get("PING_CONN_ERROR", 0),
        "gemini_timeouts": status_counts.get("GEMINI_TIMEOUT", 0),
        "in_flight_timeout": in_flight_timeout,
        "cancelled": cancelled,
        "unsubmitted": unsubmitted,
        "elapsed_min": elapsed_min,
        "budget_min": budget_min,
        "budget_pct": budget_pct,
        "budget_exhausted": budget_exhausted,
        "status_counts": dict(status_counts),
        "qfail_reasons": dict(qfail_reasons),
        "sfail_reasons": dict(sfail_reasons),
        "top_xray_errors": xray_errors.most_common(5),
        "profile_counts": profile_counts.most_common(),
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
        "avg_dl_mbps": round(
            statistics.mean(gemini_dl),
            2,
        ) if gemini_dl else 0.0,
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

    qfail_detail = ", ".join(
        f"{k}={v}"
        for k, v in sorted((summary.get("qfail_reasons") or {}).items())
    )
    sfail_detail = ", ".join(
        f"{k}={v}"
        for k, v in sorted((summary.get("sfail_reasons") or {}).items())
    )

    lines = [
        "# Github-Gemini — Build Report (v2.6)",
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
        (
            f"- Pre-filtered: unsupported={summary.get('pre_unsupported', 0)}, "
            f"ws_non_443={summary.get('ws_non_443_filtered', 0)}, "
            f"proto={summary.get('proto_filtered', 0)}, "
            f"grpc={summary.get('grpc_filtered', 0)}, "
            f"ir_domain={summary.get('ir_domain_filtered', 0)}, "
            f"xray_incompat={summary.get('xray_incompat_filtered', 0)}"
        ),
        (
            f"- TCP precheck: dropped={summary.get('tcp_dropped', 0)} "
            f"(reachable endpoints: {summary.get('tcp_reachable_endpoints', 0)}/"
            f"{summary.get('tcp_unique_endpoints', 0)} in "
            f"{summary.get('tcp_duration_s', 0.0)}s)"
        ),
        f"- Tested: {summary['tested']}",
        f"- Alive: {summary['alive']}",
        f"- Allowed country: {summary.get('allowed_country', 0)}",
        f"- Iran alive: {summary.get('iran_alive', 0)}",
        f"- Gemini pass: {summary['raw_gemini']}",
        (
            f"- Quality fail: {summary['quality_rejects']}"
            + (f" ({qfail_detail})" if qfail_detail else "")
        ),
        (
            f"- Sustained fail: {summary.get('sustained_rejects', 0)}"
            + (f" ({sfail_detail})" if sfail_detail else "")
        ),
        f"- Low score reject: {summary.get('low_score_rejects', 0)}",
        f"- Egress IP dedup: {summary.get('egress_ip_dedup', 0)}",
        f"- GreyNoise reject: {summary['gn_excluded']}",
        (
            f"- Timeouts: {summary.get('timeouts', 0)} "
            f"(ping={summary.get('ping_timeouts', 0)}, "
            f"xray_port={summary.get('xray_port_timeouts', 0)}, "
            f"singbox_port={summary.get('singbox_port_timeouts', 0)}, "
            f"gemini={summary.get('gemini_timeouts', 0)}, "
            f"in-flight={summary.get('in_flight_timeout', 0)})"
        ),
        (
            f"- Core config errors: xray={summary.get('xray_config_errors', 0)}, "
            f"sing-box={summary.get('singbox_config_errors', 0)} | "
            f"Ping conn errors: {summary.get('ping_conn_errors', 0)}"
        ),
        (
            f"- Cancelled: {summary.get('cancelled', 0)} "
            f"(unsubmitted after deadline: {summary.get('unsubmitted', 0)})"
        ),
        (
            f"- Final subscription: {summary['in_sub']} "
            f"(Gemini: {summary.get('final_gemini', len(gemini_nodes))}, "
            f"Iran: {summary.get('final_iran', len(iran_nodes or []))}, "
            f"Alive-only: {summary.get('final_alive_only', 0)})"
        ),
        "",
        "## Latency and stability",
        "",
        f"- Median ping: {summary['median_ping']} ms",
        f"- Median P95: {summary['median_p95']} ms",
        f"- Median jitter: {summary['median_jitter']} ms",
        f"- Mean probe success rate: {summary.get('avg_success_rate', 0.0) * 100:.1f}%",
        f"- Mean Gemini quality score: {summary.get('avg_quality_score', 0.0)}",
        f"- Mean Gemini download speed: {summary.get('avg_dl_mbps', 0.0)} Mbps",
        "",
        "## Failure and status breakdown",
        "",
        "| Status | Count |",
        "|---|---:|",
    ]

    for status_name, count in sorted(
        (summary.get("status_counts") or {}).items(),
        key=lambda kv: (-kv[1], kv[0]),
    ):
        lines.append(f"| {status_name} | {count} |")

    top_xray_errors = summary.get("top_xray_errors") or []
    if top_xray_errors:
        lines += [
            "",
            "## Top core startup errors",
            "",
            "| Error | Count |",
            "|---|---:|",
        ]
        for err_msg, count in top_xray_errors:
            safe_msg = str(err_msg).replace("|", "/")
            lines.append(f"| {safe_msg} | {count} |")

    profile_counts = summary.get("profile_counts") or []
    if profile_counts:
        lines += [
            "",
            "## Final subscription profile breakdown",
            "",
            "| Protocol | Security | Network | Port | Count |",
            "|---|---|---|---|---:|",
        ]
        for (proto, sec, net, port_b), count in profile_counts:
            lines.append(
                f"| {proto} | {sec} | {net} | {port_b} | {count} |"
            )

    lines += [
        "",
        "## Gemini nodes ranking",
        "",
        "| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for index, node in enumerate(gemini_nodes, 1):
        ping_val = node.get("ping", node.get("median_ping", node.get("median", 0)))
        med_val = node.get("median_ping", node.get("median", 0))
        p95_val = node.get("p95_ping", node.get("p95", 0))
        r_score = node.get("rank_score", node.get("quality_score", 0.0))
        lines.append(
            f"| {index} | {node['loc']} | "
            f"{node['quality_score']:.2f} | "
            f"{ping_val} | {med_val} | {p95_val} | "
            f"{node['jitter']} | "
            f"{node['success_rate'] * 100:.0f}% | "
            f"{r_score:.2f} | "
            f"{node.get('dl_mbps', 0.0):.2f} | "
            f"{node.get('up_mbps', 0.0):.2f} |"
        )

    if iran_nodes:
        lines += [
            "",
            "## Iran nodes ranking",
            "",
            "| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |",
            "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for index, node in enumerate(iran_nodes, 1):
            ping_val = node.get("ping", node.get("median_ping", node.get("median", 0)))
            med_val = node.get("median_ping", node.get("median", 0))
            p95_val = node.get("p95_ping", node.get("p95", 0))
            r_score = node.get("rank_score", node.get("quality_score", 0.0))
            lines.append(
                f"| {index} | {node['loc']} | "
                f"{node['quality_score']:.2f} | "
                f"{ping_val} | {med_val} | {p95_val} | "
                f"{node['jitter']} | "
                f"{node['success_rate'] * 100:.0f}% | "
                f"{r_score:.2f} | "
                f"{node.get('dl_mbps', 0.0):.2f} | "
                f"{node.get('up_mbps', 0.0):.2f} |"
            )

    lines += [
        "",
        "## Per-subscription statistics",
        "",
        "| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]

    for st in sub_stats:
        uniq = int(st.get("unique", 0))
        final_cnt = int(st.get("final", 0))
        rate = (final_cnt / uniq * 100.0) if uniq > 0 else 0.0
        status_str = str(st.get("status", "OK")).replace("|", "/")
        lines.append(
            f"| {sub_short_name(st['url'])} | "
            f"{st['fetched']} | {uniq} | "
            f"{st['alive']} | {st['gemini']} | "
            f"{final_cnt} | {rate:.1f}% | {status_str} |"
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
        description="Github-Gemini Subscription Builder v2.6"
    )
    parser.add_argument("--settings", default="settings.json")
    parser.add_argument("--configs-file")
    parser.add_argument("--out-prefix", default="Github-Gemini")
    parser.add_argument("--xray")
    parser.add_argument("--sing-box", dest="sing_box")
    parser.add_argument("--workers", type=int)
    parser.add_argument("--max-configs", type=int)
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()

    settings = load_settings(args.settings)
    cfg = get_settings(settings, args)

    deadline = started_mono + cfg["runtime_budget_min"] * 60.0

    print("=" * 75)
    print("       GITHUB-GEMINI SUBSCRIPTION BUILDER v2.6")
    print("=" * 75)
    print(
        f"Workers={cfg['workers']} | "
        f"Samples={cfg['latency_samples']} | "
        f"MinSuccess={cfg['latency_min_success']} | "
        f"MaxMedian={cfg['max_latency_ms']}ms | "
        f"MaxP95={cfg['latency_max_p95_ms']}ms | "
        f"MaxJitter={cfg['max_jitter_ms']}ms"
    )
    print(
        f"Runtime budget={cfg['runtime_budget_min']} min | "
        f"TCPPrecheck={cfg['tcp_precheck']} | "
        f"BlockWSNon443={cfg['block_ws_non_443']} | "
        f"BlockGRPC={cfg['block_grpc']} | "
        f"BlockIR={cfg['block_ir_domains']} | "
        f"XrayV26={cfg['strict_xray_v26_compat']}"
    )

    # --------------------------------------------------------
    # 1. Collect
    # --------------------------------------------------------

    if args.configs_file:
        items, sub_stats = load_local_configs(
            args.configs_file,
            cfg["require_fingerprint"],
            cfg["require_fingerprint_anytls"],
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
            cfg["require_fingerprint_anytls"],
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
    # 2. Pre-validate & TCP Precheck
    # --------------------------------------------------------

    print(
        f"[*] Pre-validating and TCP prechecking {len(items)} configs "
        f"({cfg['tcp_precheck_workers']} workers, "
        f"timeout={cfg['tcp_precheck_timeout_s']}s)..."
    )

    items, pre_stats = prefilter_and_tcp_precheck(items, cfg, deadline)

    print(
        f"[+] Ready for testing: {len(items)} | "
        f"unsupported={pre_stats['pre_unsupported']} | "
        f"proto={pre_stats['proto_filtered']} | "
        f"ws_non_443={pre_stats['ws_non_443_filtered']} | "
        f"grpc={pre_stats['grpc_filtered']} | "
        f"ir_domain={pre_stats['ir_domain_filtered']} | "
        f"xray_incompat={pre_stats['xray_incompat_filtered']} | "
        f"tcp_dropped={pre_stats['tcp_dropped']} "
        f"({pre_stats['reachable_endpoints']}/{pre_stats['unique_endpoints']} "
        f"endpoints reachable in {pre_stats['duration_s']}s)"
    )

    # --------------------------------------------------------
    # 3. Cores (Xray & sing-box)
    # --------------------------------------------------------

    xray_path = find_xray(args.xray)
    if not xray_path:
        print("[!] Xray binary not found.")
        sys.exit(2)

    print(f"[+] Xray: {xray_path}")

    singbox_path = find_singbox(args.sing_box)
    if singbox_path:
        print(f"[+] sing-box: {singbox_path}")
    else:
        print("[!] sing-box binary not found (anytls configs will be skipped).")

    workdir = os.path.join(
        os.environ.get("RUNNER_TEMP", os.environ.get("TEMP", "/tmp")),
        "gemini_tester",
    )
    os.makedirs(workdir, exist_ok=True)

    # --------------------------------------------------------
    # 4. Bounded parallel testing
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
                f"rank={result.get('rank_score', result['quality_score']):.2f} "
                f"dl={result.get('dl_mbps', 0.0):.1f}Mbps "
                f"ping={result['ping']:.0f}ms "
                f"jitter={result['jitter']:.0f}ms "
                f"ok={result['latency_samples_ok']}/{result['latency_samples_total']} "
                f"{name}"
            )
        elif status == "PASS_IRAN":
            tprint(
                f"[{done}] IRAN "
                f"rank={result.get('rank_score', result['quality_score']):.2f} "
                f"dl={result.get('dl_mbps', 0.0):.1f}Mbps "
                f"ping={result['ping']:.0f}ms "
                f"jitter={result['jitter']:.0f}ms "
                f"{name}"
            )
        else:
            tprint(f"[{done}] {status:<20} {name}")

    results, sched_stats = run_bounded_tests(
        items=items,
        test_fn=lambda item: test_config(
            xray_path, item, cfg, workdir, singbox_path=singbox_path
        ),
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
    # 5. Categorize, rank, trim weak tail & deduplicate egress IP
    # --------------------------------------------------------

    gemini_ok, iran_ok, alive_only = categorize_and_rank_results(results, cfg)
    gemini_ok, iran_ok, alive_only, refine_stats = refine_ranked_groups(
        gemini_ok, iran_ok, alive_only, cfg
    )

    # --------------------------------------------------------
    # 6. GreyNoise (applied to Gemini, Iran, and eligible alive-only)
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
    # 7. Final subscription
    # --------------------------------------------------------

    final_links = build_final_subscription(
        gemini_ok, iran_ok, alive_only, cfg
    )

    # --------------------------------------------------------
    # 8. Per-subscription & global statistics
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

    final_nodes = (
        list(gemini_ok)
        + list(iran_ok)
        + (list(alive_only) if cfg.get("include_alive_no_gemini", False) else [])
    )
    for node in final_nodes:
        st = by_sub.get(node.get("sub"))
        if st:
            st["final"] += 1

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
        refine_stats=refine_stats,
        pre_stats=pre_stats,
    )

    # --------------------------------------------------------
    # 9. Console report
    # --------------------------------------------------------

    print()
    print("=" * 75)
    print("FINAL REPORT")
    print("=" * 75)
    print(
        f"Pre-filtered: unsupported={summary['pre_unsupported']} | "
        f"proto={summary['proto_filtered']} | "
        f"ws_non_443={summary['ws_non_443_filtered']} | "
        f"grpc={summary['grpc_filtered']} | "
        f"ir_domain={summary['ir_domain_filtered']} | "
        f"xray_incompat={summary['xray_incompat_filtered']} | "
        f"tcp_dropped={summary['tcp_dropped']} ({summary['tcp_duration_s']}s)"
    )
    print(f"Tested (Xray/sing-box): {summary['tested']}")
    print(f"Alive: {summary['alive']}")
    print(f"Allowed country: {summary['allowed_country']}")
    print(f"Iran alive: {summary['iran_alive']}")
    print(f"Gemini pass: {summary['raw_gemini']}")
    print(f"Quality fail: {summary['quality_rejects']}")
    print(f"Sustained fail: {summary['sustained_rejects']}")
    print(f"Low score reject: {summary['low_score_rejects']}")
    print(f"Egress IP dedup: {summary['egress_ip_dedup']}")
    print(f"GreyNoise reject: {summary['gn_excluded']}")
    print(
        f"Timeouts: {summary['timeouts']} "
        f"(ping={summary['ping_timeouts']}, "
        f"xray_port={summary['xray_port_timeouts']}, "
        f"singbox_port={summary['singbox_port_timeouts']}, "
        f"gemini={summary['gemini_timeouts']}, "
        f"in-flight={summary['in_flight_timeout']})"
    )
    print(
        f"Core config errors: xray={summary['xray_config_errors']}, "
        f"sing-box={summary['singbox_config_errors']} | "
        f"Ping conn errors: {summary['ping_conn_errors']}"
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
    print(f"Mean Gemini download speed: {summary['avg_dl_mbps']} Mbps")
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
        r_score = result.get("rank_score", result["quality_score"])
        print(
            f"{index:>2}. {result['loc']} "
            f"Rank={r_score:>6.2f} "
            f"DL={result.get('dl_mbps', 0.0):>6.1f}M "
            f"UP={result.get('up_mbps', 0.0):>5.1f}M "
            f"Med={result['median']:>6.1f} "
            f"Jit={result['jitter']:>5.1f} "
            f"{result['name'][:20]}"
        )

    if iran_ok:
        print()
        print("TOP IRAN NODES")
        print("-" * 75)
        for index, result in enumerate(iran_ok[:10], 1):
            r_score = result.get("rank_score", result["quality_score"])
            print(
                f"{index:>2}. IR "
                f"Rank={r_score:>6.2f} "
                f"DL={result.get('dl_mbps', 0.0):>6.1f}M "
                f"Med={result['median']:>6.1f} "
                f"Jit={result['jitter']:>5.1f} "
                f"{result['name'][:22]}"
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
            f"gem={st['gemini']:>4} "
            f"fin={st['final']:>4} "
            f"[{st['status']}]"
        )

    # --------------------------------------------------------
    # 10. Output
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
