
#!/usr/bin/env python3
# Independent quality ranking. Original tester.py remains unchanged.

import base64
import concurrent.futures
import importlib.util
import json
import os
import statistics
import subprocess
import tempfile
import time
import socket
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE = "https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt"
XRAY = os.environ.get("XRAY", "./bin/xray")
MAX_OUTPUT = 10
WORKERS = 8
TIMEOUT = 20
DOWNLOAD_BYTES = 1500000

def load_original_tester():
    spec = importlib.util.spec_from_file_location("original_tester", "tester.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def get_links(mod):
    req = Request(SOURCE, headers={"User-Agent": "Eternal-Sub-Top/1.0"})
    with urlopen(req, timeout=30) as r:
        content = r.read().decode("utf-8", "ignore")
    return list(dict.fromkeys(mod.content_to_links(content)))

def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]

def curl_test(port, url):
    cmd = [
        "curl", "-L", "-sS",
        "--max-time", str(TIMEOUT),
        "--socks5-hostname", f"127.0.0.1:{port}",
        "-o", "/dev/null",
        "-w", "%{time_total} %{speed_download}",
        url
    ]
    try:
        p = subprocess.run(
            cmd, capture_output=True, text=True,
            timeout=TIMEOUT + 5
        )
        if p.returncode != 0:
            return None
        values = p.stdout.strip().split()
        if len(values) != 2:
            return None
        elapsed, speed = map(float, values)
        if elapsed <= 0:
            return None
        return elapsed, speed
    except Exception:
        return None

def test_node(link, mod):
    outbound = mod.link_outbound(link)
    if not outbound:
        return None

    port = free_port()
    config = {
        "log": {"loglevel": "none"},
        "inbounds": [{
            "listen": "127.0.0.1",
            "port": port,
            "protocol": "socks",
            "settings": {"auth": "noauth", "udp": False}
        }],
        "outbounds": [outbound]
    }

    with tempfile.TemporaryDirectory() as td:
        cfg = Path(td) / "config.json"
        cfg.write_text(json.dumps(config), encoding="utf-8")

        proc = None
        try:
            proc = subprocess.Popen(
                [XRAY, "run", "-c", str(cfg)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

            ready = False
            for _ in range(40):
                if proc.poll() is not None:
                    return None
                try:
                    with socket.create_connection(
                        ("127.0.0.1", port), timeout=0.3
                    ):
                        ready = True
                        break
                except OSError:
                    time.sleep(0.25)

            if not ready:
                return None

            trace_url = "https://www.cloudflare.com/cdn-cgi/trace"
            download_url = (
                f"https://speed.cloudflare.com/__down?bytes={DOWNLOAD_BYTES}"
            )

            latencies = []
            for _ in range(3):
                result = curl_test(port, trace_url)
                if result:
                    latencies.append(result[0] * 1000)

            # Require at least 2 successful connection checks out of 3.
            if len(latencies) < 2:
                return None

            speeds = []
            for _ in range(2):
                result = curl_test(port, download_url)
                if result and result[1] > 0:
                    speeds.append(result[1] / 1_000_000)

            if not speeds:
                return None

            latency = statistics.median(latencies)
            speed = statistics.median(speeds)

            avg_latency = statistics.mean(latencies)
            jitter = (
                statistics.pstdev(latencies) / avg_latency
                if avg_latency else 1
            )

            stability = 1 / (1 + jitter)
            latency_factor = 1 / (1 + latency / 1000)

            score = speed * stability * latency_factor

            return {
                "link": link,
                "latency": round(latency, 1),
                "jitter": round(jitter, 3),
                "speed": round(speed, 2),
                "score": round(score, 4)
            }

        except Exception:
            return None

        finally:
            if proc:
                proc.terminate()
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    proc.kill()

def main():
    if not Path(XRAY).exists():
        raise SystemExit("Xray binary not found.")

    mod = load_original_tester()
    links = get_links(mod)

    print(f"Input nodes: {len(links)}")

    if not links:
        raise SystemExit("No input nodes. Previous Top output preserved.")

    results = []

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=WORKERS
    ) as pool:
        futures = {
            pool.submit(test_node, link, mod): link
            for link in links
        }

        for i, future in enumerate(
            concurrent.futures.as_completed(futures), 1
        ):
            try:
                result = future.result()
                if result:
                    results.append(result)
            except Exception:
                pass

            print(
                f"Progress {i}/{len(futures)} | "
                f"passed: {len(results)}",
                flush=True
            )

    if not results:
        raise SystemExit(
            "No nodes passed. Previous Top subscription preserved."
        )

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    chosen = results[:MAX_OUTPUT]

    plain = "\n".join(x["link"] for x in chosen) + "\n"
    encoded = base64.b64encode(
        plain.encode("utf-8")
    ).decode("ascii") + "\n"

    Path("Github-Gemini-Top.txt").write_text(
        encoded, encoding="utf-8"
    )
    Path("Github-Gemini-Top-plain.txt").write_text(
        plain, encoding="utf-8"
    )

    report = [
        "# Gemini Top Quality Report",
        "",
        f"- Input nodes: {len(links)}",
        f"- Passed tests: {len(results)}",
        f"- Published nodes: {len(chosen)}",
        "",
        "| Rank | Latency ms | Download Mbps | Jitter | Score |",
        "|---:|---:|---:|---:|---:|"
    ]

    for i, x in enumerate(chosen, 1):
        report.append(
            f"| {i} | {x['latency']} | {x['speed']} "
            f"| {x['jitter']} | {x['score']} |"
        )

    report += [
        "",
        "Measurements are from GitHub Actions. "
        "Local network performance may differ."
    ]

    Path("TOP-REPORT.md").write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print(f"Published {len(chosen)} nodes.")

if __name__ == "__main__":
    main()
