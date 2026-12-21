# Github-Gemini — Build Report (v2.6)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50738478343
- **Date UTC:** 2026-12-21 05:57
- **Duration:** 4.77 min
- **Runtime Budget:** 4.77 / 90.0 min (5.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=427, ws_non_443=1085, proto=0, grpc=336, ir_domain=513, xray_incompat=13
- TCP precheck: dropped=433 (reachable endpoints: 2451/2817 in 10.57s)
- Tested: 3696
- Alive: 523
- Allowed country: 319
- Iran alive: 0
- Gemini pass: 43
- Quality fail: 15 (jitter=12, ka=3)
- Sustained fail: 0
- Low score reject: 0
- Egress IP dedup: 3
- GreyNoise reject: 0
- Timeouts: 1042 (ping=1038, xray_port=0, singbox_port=0, gemini=4, in-flight=0)
- Core config errors: xray=0, sing-box=0 | Ping conn errors: 2037
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 25 (Gemini: 25, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 593.78 ms
- Median P95: 674.99 ms
- Median jitter: 41.64 ms
- Mean probe success rate: 92.1%
- Mean Gemini quality score: 64.1
- Mean Gemini download speed: 24.98 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2037 |
| PING_TIMEOUT | 1038 |
| GEMINI_BLOCKED | 265 |
| OTHER_COUNTRY | 204 |
| HIGH_JITTER | 98 |
| PASS_GEMINI | 28 |
| GEMINI_QFAIL | 15 |
| GEMINI_NET_ERR_35 | 7 |
| GEMINI_TIMEOUT | 4 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 10 |
| vless | reality | tcp | other | 5 |
| vmess | tls | tcp | other | 4 |
| vless | reality | xhttp | other | 1 |
| vless | reality | xhttp | 443 | 1 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | xhttp | other | 1 |
| vless | tls | xhttp | 443 | 1 |
| vless | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | FR | 67.64 | 487.67 | 487.67 | 504.87 | 17.19 | 100% | 71.25 | 32.86 | 9.02 |
| 2 | DE | 67.35 | 492.27 | 492.27 | 510.37 | 18.1 | 100% | 71.07 | 32.84 | 8.66 |
| 3 | DE | 69.02 | 508.99 | 508.99 | 514.37 | 5.37 | 100% | 70.45 | 26.49 | 7.16 |
| 4 | FR | 68.26 | 485.62 | 485.62 | 499.41 | 13.79 | 100% | 70.20 | 27.18 | 7.32 |
| 5 | NL | 70.18 | 457.8 | 457.8 | 465.89 | 8.09 | 100% | 70.02 | 23.09 | 7.36 |
| 6 | NL | 66.59 | 491.56 | 491.56 | 514.92 | 23.35 | 100% | 69.77 | 29.29 | 7.22 |
| 7 | FR | 66.46 | 500.52 | 500.52 | 522.83 | 22.32 | 100% | 68.96 | 26.64 | 6.65 |
| 8 | FR | 65.97 | 470.71 | 470.71 | 503.78 | 33.06 | 100% | 68.94 | 27.59 | 7.32 |
| 9 | NL | 65.53 | 502.43 | 502.43 | 531.02 | 28.59 | 100% | 68.93 | 28.49 | 6.35 |
| 10 | SE | 67.32 | 557.27 | 557.27 | 563.97 | 6.71 | 100% | 68.82 | 24.56 | 6.39 |
| 11 | DE | 57.58 | 659.35 | 659.35 | 723.25 | 63.9 | 100% | 68.43 | 55.42 | 6.36 |
| 12 | DE | 66.59 | 532.85 | 532.85 | 547.85 | 15.0 | 100% | 68.26 | 24.21 | 6.17 |
| 13 | DE | 64.36 | 504.73 | 504.73 | 542.13 | 37.4 | 100% | 68.23 | 28.52 | 6.38 |
| 14 | DE | 64.58 | 559.77 | 559.77 | 582.9 | 23.13 | 100% | 67.56 | 25.76 | 6.22 |
| 15 | DE | 65.37 | 495.07 | 495.07 | 526.71 | 31.64 | 100% | 67.08 | 22.95 | 7.00 |
| 16 | FR | 63.58 | 470.99 | 470.99 | 526.0 | 55.02 | 100% | 67.03 | 25.97 | 7.47 |
| 17 | NL | 63.11 | 509.55 | 509.55 | 557.01 | 47.46 | 100% | 66.51 | 25.23 | 6.12 |
| 18 | TR | 60.61 | 587.59 | 587.59 | 637.85 | 50.26 | 100% | 64.39 | 23.39 | 5.74 |
| 19 | ES | 61.24 | 673.87 | 673.87 | 699.94 | 26.07 | 100% | 63.95 | 21.27 | 4.96 |
| 20 | GB | 58.46 | 526.54 | 526.54 | 627.26 | 100.72 | 100% | 62.73 | 22.41 | 6.91 |
| 21 | ES | 54.35 | 541.3 | 541.3 | 725.62 | 184.32 | 100% | 62.59 | 29.93 | 9.27 |
| 22 | SE | 54.44 | 642.03 | 642.03 | 761.3 | 119.27 | 100% | 60.29 | 22.32 | 5.23 |
| 23 | DE | 66.24 | 511.83 | 511.83 | 533.21 | 21.38 | 100% | 55.02 | 6.18 | 7.25 |
| 24 | GB | 65.15 | 454.7 | 454.7 | 499.56 | 44.86 | 100% | 54.44 | 6.23 | 7.08 |
| 25 | RO | 62.48 | 687.01 | 687.01 | 702.51 | 15.5 | 100% | 51.95 | 5.66 | 3.28 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 1 | 1 | 0 | 0 | 0 | 0.0% | OK |
| wiki/anytls.txt | 24 | 24 | 1 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 77 | 22 | 5 | 1 | 1 | 4.5% | OK |
| rtwo2/top.txt | 554 | 149 | 70 | 10 | 8 | 5.4% | OK |
| pourih/verified.txt | 803 | 41 | 31 | 5 | 4 | 9.8% | OK |
| miladtahanian/sub.txt | 178 | 64 | 3 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 115 | 30 | 5 | 2 | 1 | 3.3% | OK |
| roosterkid/V2RAY_RAW.txt | 67 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 128 | 60 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 562 | 25 | 15 | 3 | 1 | 4.0% | OK |
| Au1rxx/v2ray-base64.txt | 1656 | 23 | 8 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2017 | 68 | 30 | 4 | 3 | 4.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 8102 | 489 | 7 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 213 | 2 | 2 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 248 | 75 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2210 | 142 | 5 | 2 | 1 | 0.7% | OK |
| Farid-Karimi/mixed_iran.txt | 283 | 29 | 3 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 181 | 49 | 19 | 3 | 1 | 2.0% | OK |
| radarhub.top/vless.txt | 1360 | 740 | 175 | 3 | 0 | 0.0% | OK |
| mheidari98/vless | 7866 | 3590 | 91 | 7 | 3 | 0.1% | OK |
| hamedcode/vless.txt | 6143 | 248 | 10 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 632 | 43 | 2 | 1 | 0.2% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt