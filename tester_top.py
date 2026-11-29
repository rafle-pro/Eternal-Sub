#!/usr/bin/env python3
# Three-stage independent quality tester.
# tester.py and the original Gemini builder are intentionally unchanged.

import base64
import concurrent.futures
import importlib.util
import json
import os
import re
import socket
import statistics
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

SOURCE = "https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt"
XRAY = os.environ.get("XRAY", "./bin/xray")

MAX_OUTPUT = int(os.environ.get("TOP_N", "10"))
MIN_PUBLISH = int(os.environ.get("MIN_PUBLISH", "3"))
WORKERS = int(os.environ.get("WORKERS", "8"))

CONNECT_TIMEOUT = 8
REQUEST_TIMEOUT = 15
DOWNLOAD_TIMEOUT = 25
STABILITY_PROBES = 10
STABILITY_INTERVAL = 2.0
DOWNLOAD_BYTES = 2_000_000
MIN_DOWNLOAD_FRACTION = 0.90

CONNECT_TARGETS = [
    ("cloudflare-trace", "https://www.cloudflare.com/cdn-cgi/trace"),
    ("ipify", "https://api.ipify.org"),
    ("checkip", "https://checkip.amazonaws.com"),
]

STABILITY_TARGETS = [
    "https://www.cloudflare.com/cdn-cgi/trace",
    "https://api.ipify.org",
]

DOWNLOAD_URL = (
    "https://speed.cloudflare.com/__down?bytes=" + str(DOWNLOAD_BYTES)
)


def load_original_tester():
    spec = importlib.util.spec_from_file_location("original_tester", "tester.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load tester.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def get_links(mod):
    req = Request(SOURCE, headers={"User-Agent": "Eternal-Sub-Top/2.0"})
    with urlopen(req, timeout=30) as response:
        content = response.read().decode("utf-8", "ignore")
    return list(dict.fromkeys(mod.content_to_links(content)))


def free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def curl_probe(port, url, timeout=REQUEST_TIMEOUT):
    """Fresh curl process/connection; return validated HTTP result and timings."""
    command = [
        "curl", "-L", "--silent", "--show-error",
        "--connect-timeout", str(CONNECT_TIMEOUT),
        "--max-time", str(timeout),
        "--socks5-hostname", f"127.0.0.1:{port}",
        "-o", "/dev/null",
        "-w", "%{http_code} %{time_appconnect} %{time_starttransfer} "
              "%{time_total} %{size_download}",
        url,
    ]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout + 3
        )
        if completed.returncode != 0:
            return None
        fields = completed.stdout.strip().split()
        if len(fields) != 5:
            return None
        status = int(fields[0])
        tls_ms = float(fields[1]) * 1000
        ttfb_ms = float(fields[2]) * 1000
        total_s = float(fields[3])
        received = float(fields[4])
        if status < 200 or status >= 400 or total_s <= 0 or received <= 0:
            return None
        return {
            "status": status,
            "tls_ms": tls_ms,
            "ttfb_ms": ttfb_ms,
            "total_s": total_s,
            "bytes": received,
        }
    except Exception:
        return None


def curl_download(port, url):
    command = [
        "curl", "-L", "--silent", "--show-error",
        "--connect-timeout", str(CONNECT_TIMEOUT),
        "--max-time", str(DOWNLOAD_TIMEOUT),
        "--socks5-hostname", f"127.0.0.1:{port}",
        "-o", "/dev/null",
        "-w", "%{http_code} %{time_total} %{size_download} %{speed_download}",
        url,
    ]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True,
            timeout=DOWNLOAD_TIMEOUT + 4
        )
        if completed.returncode != 0:
            return None
        fields = completed.stdout.strip().split()
        if len(fields) != 4:
            return None
        status = int(fields[0])
        elapsed = float(fields[1])
        received = float(fields[2])
        bytes_per_second = float(fields[3])
        if status != 200 or elapsed <= 0:
            return None
        if received < DOWNLOAD_BYTES * MIN_DOWNLOAD_FRACTION:
            return None
        if bytes_per_second <= 0:
            return None
        return (bytes_per_second * 8) / 1_000_000
    except Exception:
        return None


def longest_failure_streak(flags):
    longest = current = 0
    for passed in flags:
        if passed:
            current = 0
        else:
            current += 1
            longest = max(longest, current)
    return longest


def test_node(link, mod):
    outbound = mod.link_outbound(link)
    if not outbound:
        return {"link": link, "stage": "parse", "reason": "unsupported_or_invalid_link"}

    port = free_port()
    config = {
        "log": {"loglevel": "warning"},
        "inbounds": [{
            "listen": "127.0.0.1",
            "port": port,
            "protocol": "socks",
            "settings": {"auth": "noauth", "udp": False},
        }],
        "outbounds": [outbound],
    }

    with tempfile.TemporaryDirectory(prefix="eternal-top-") as temp_dir:
        config_path = Path(temp_dir) / "config.json"
        config_path.write_text(json.dumps(config), encoding="utf-8")
        process = None

        try:
            process = subprocess.Popen(
                [XRAY, "run", "-c", str(config_path)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            ready = False
            for _ in range(40):
                if process.poll() is not None:
                    return {"link": link, "stage": "xray", "reason": "xray_exited"}
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=0.3):
                        ready = True
                        break
                except OSError:
                    time.sleep(0.25)

            if not ready:
                return {"link": link, "stage": "xray", "reason": "socks_not_ready"}

            # Stage 1: end-to-end HTTPS reachability through the Xray SOCKS tunnel.
            reachability = []
            reachability_details = []
            for target_name, target_url in CONNECT_TARGETS:
                result = curl_probe(port, target_url)
                reachability.append(result is not None)
                reachability_details.append(
                    f"{target_name}:{'ok' if result else 'fail'}"
                )

            reachability_passes = sum(reachability)
            if reachability_passes < 2:
                return {
                    "link": link, "stage": "connectivity",
                    "reason": "https_targets_below_2_of_3",
                    "connect_detail": ",".join(reachability_details),
                }

            # Stage 2: ten fresh HTTPS requests, alternating independent targets.
            # This is a short screening test, not a guarantee of all-day uptime.
            stability_times = []
            stability_flags = []
            for index in range(STABILITY_PROBES):
                target = STABILITY_TARGETS[index % len(STABILITY_TARGETS)]
                result = curl_probe(port, target)
                stability_flags.append(result is not None)
                if result:
                    stability_times.append(result["ttfb_ms"])
                if index < STABILITY_PROBES - 1:
                    time.sleep(STABILITY_INTERVAL)

            stability_passes = sum(stability_flags)
            failure_streak = longest_failure_streak(stability_flags)
            if stability_passes < 9 or failure_streak >= 2:
                return {
                    "link": link, "stage": "stability",
                    "reason": (
                        f"only_{stability_passes}_of_{STABILITY_PROBES}_passed;"
                        f"max_failure_streak_{failure_streak}"
                    ),
                    "connect_passes": reachability_passes,
                    "stability_passes": stability_passes,
                }

            latency_ms = statistics.median(stability_times)
            if len(stability_times) >= 2:
                median_latency = statistics.median(stability_times)
                mad = statistics.median(
                    [abs(value - median_latency) for value in stability_times]
                )
                jitter_ratio = (1.4826 * mad / median_latency) if median_latency else 1.0
            else:
                jitter_ratio = 1.0

            # Stage 3: three independent downloads; require at least two valid samples.
            download_speeds = []
            for _ in range(3):
                speed = curl_download(port, DOWNLOAD_URL)
                if speed is not None:
                    download_speeds.append(speed)

            if len(download_speeds) < 2:
                return {
                    "link": link, "stage": "speed",
                    "reason": f"only_{len(download_speeds)}_of_3_downloads_valid",
                    "connect_passes": reachability_passes,
                    "stability_passes": stability_passes,
                }

            median_mbps = statistics.median(download_speeds)
            stability_ratio = stability_passes / STABILITY_PROBES
            score = (
                median_mbps
                * stability_ratio
                / (1.0 + jitter_ratio)
                / (1.0 + latency_ms / 1000.0)
            )

            return {
                "link": link,
                "stage": "passed",
                "connect_passes": reachability_passes,
                "stability_passes": stability_passes,
                "latency": round(latency_ms, 1),
                "jitter": round(jitter_ratio, 3),
                "speed": round(median_mbps, 2),
                "score": round(score, 4),
                "download_samples": [round(x, 2) for x in download_speeds],
            }

        except Exception as error:
            return {
                "link": link, "stage": "error",
                "reason": type(error).__name__,
            }
        finally:
            if process is not None:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=2)


def add_rank_label(link, rank, result):
    # Preserve the original URI while replacing only its display-name fragment.
    base = link.split("#", 1)[0]
    label = f"TOP-{rank:02d} | {result['speed']:.2f}Mbps | {result['latency']:.0f}ms"
    return base + "#" + quote(label, safe="-._~")


def main():
    if not Path(XRAY).is_file():
        raise SystemExit(f"Xray binary not found: {XRAY}")
    if MAX_OUTPUT < 1 or MIN_PUBLISH < 1:
        raise SystemExit("TOP_N and MIN_PUBLISH must be positive integers.")

    mod = load_original_tester()
    links = get_links(mod)
    print(f"Input nodes: {len(links)}", flush=True)

    if not links:
        raise SystemExit("No input nodes. Previous Top output preserved.")

    passed = []
    rejected = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as executor:
        futures = {executor.submit(test_node, link, mod): link for link in links}
        for index, future in enumerate(concurrent.futures.as_completed(futures), 1):
            try:
                result = future.result()
            except Exception as error:
                result = {
                    "link": futures[future],
                    "stage": "error",
                    "reason": type(error).__name__,
                }

            if result.get("stage") == "passed":
                passed.append(result)
            else:
                rejected.append(result)

            print(
                f"Progress {index}/{len(futures)} | "
                f"passed all stages: {len(passed)}",
                flush=True,
            )

    if len(passed) < MIN_PUBLISH:
        raise SystemExit(
            f"Only {len(passed)} nodes passed all stages; minimum is {MIN_PUBLISH}. "
            "Previous Top files preserved."
        )

    passed.sort(key=lambda item: item["score"], reverse=True)
    chosen = passed[:MAX_OUTPUT]

    plain_lines = [
        add_rank_label(item["link"], rank, item)
        for rank, item in enumerate(chosen, 1)
    ]
    plain = "\n".join(plain_lines) + "\n"
    encoded = base64.b64encode(plain.encode("utf-8")).decode("ascii") + "\n"

    # Write temporary files first, then atomically replace only the Top outputs.
    output_pairs = [
        ("Github-Gemini-Top.txt", encoded),
        ("Github-Gemini-Top-plain.txt", plain),
    ]
    for filename, content in output_pairs:
        temp_path = Path(filename + ".tmp")
        temp_path.write_text(content, encoding="utf-8")
        temp_path.replace(filename)

    stage_counts = {}
    for item in rejected:
        stage_counts[item.get("stage", "unknown")] = (
            stage_counts.get(item.get("stage", "unknown"), 0) + 1
        )

    report = [
        "# Gemini Top Quality Report",
        "",
        "Gemini is not retested here. Input comes from the original Gemini-tested subscription.",
        "",
        f"- Input nodes: {len(links)}",
        f"- Passed all three stages: {len(passed)}",
        f"- Published nodes: {len(chosen)}",
        f"- Rejected nodes: {len(rejected)}",
        "",
        "## Test method",
        "",
        "1. Connectivity: 3 independent HTTPS targets; at least 2 must succeed.",
        "2. Stability: 10 fresh HTTPS requests, alternating targets, about 2 seconds apart; "
        "at least 9/10 must succeed and two consecutive failures are not allowed.",
        "3. Speed: 3 downloads of 2 MB; at least 2 valid downloads are required. "
        "The median throughput is used.",
        "",
        "The stability stage is a short screening sample, not a guarantee of all-day uptime.",
        "",
        "## Published nodes",
        "",
        "| Rank | Label | Connectivity | Stability | Median TTFB ms | Download Mbps | Jitter ratio | Score |",
        "|---:|---|---:|---:|---:|---:|---:|---:|",
    ]

    for rank, item in enumerate(chosen, 1):
        report.append(
            f"| {rank} | TOP-{rank:02d} | {item['connect_passes']}/3 "
            f"| {item['stability_passes']}/{STABILITY_PROBES} "
            f"| {item['latency']} | {item['speed']} "
            f"| {item['jitter']} | {item['score']} |"
        )

    report += ["", "## Rejections by stage", ""]
    if stage_counts:
        for stage, count in sorted(stage_counts.items()):
            report.append(f"- {stage}: {count}")
    else:
        report.append("- None")

    report += [
        "",
        "## Rejected node details",
        "",
        "| Stage | Reason | Connectivity | Stability |",
        "|---|---|---:|---:|",
    ]
    for item in rejected:
        reason = str(item.get("reason", "unknown")).replace("|", "/")
        report.append(
            f"| {item.get('stage', 'unknown')} | {reason} "
            f"| {item.get('connect_passes', '-')} "
            f"| {item.get('stability_passes', '-')} |"
        )

    report += [
        "",
        "Measurements are from GitHub Actions. Actual performance can differ by "
        "client, ISP, route, time of day, and destination.",
        "",
    ]
    Path("TOP-REPORT.md").write_text("\n".join(report), encoding="utf-8")

    print(
        f"Published {len(chosen)} nodes. "
        f"Passed all stages: {len(passed)}. Rejected: {len(rejected)}.",
        flush=True,
    )


if __name__ == "__main__":
    main()
