# Github-Gemini — Build Report (v2.6)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50683978259
- **Date UTC:** 2026-12-20 21:48
- **Duration:** 4.33 min
- **Runtime Budget:** 4.33 / 90.0 min (4.8%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=424, ws_non_443=857, proto=0, grpc=335, ir_domain=548, xray_incompat=13
- TCP precheck: dropped=438 (reachable endpoints: 2416/2780 in 10.54s)
- Tested: 3535
- Alive: 316
- Allowed country: 176
- Iran alive: 0
- Gemini pass: 36
- Quality fail: 15 (jitter=10, ka=5)
- Sustained fail: 0
- Low score reject: 0
- Egress IP dedup: 2
- GreyNoise reject: 0
- Timeouts: 974 (ping=972, xray_port=0, singbox_port=0, gemini=2, in-flight=0)
- Core config errors: xray=0, sing-box=0 | Ping conn errors: 2126
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 19 (Gemini: 19, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 611.01 ms
- Median P95: 763.37 ms
- Median jitter: 48.11 ms
- Mean probe success rate: 88.0%
- Mean Gemini quality score: 67.5
- Mean Gemini download speed: 36.18 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2126 |
| PING_TIMEOUT | 972 |
| OTHER_COUNTRY | 140 |
| GEMINI_BLOCKED | 131 |
| HIGH_JITTER | 121 |
| PASS_GEMINI | 21 |
| GEMINI_QFAIL | 15 |
| GEMINI_NET_ERR_35 | 7 |
| GEMINI_TIMEOUT | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 7 |
| vless | reality | tcp | other | 5 |
| vmess | tls | tcp | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | reality | xhttp | other | 1 |
| vmess | tls | xhttp | other | 1 |
| vless | tls | ws | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | GB | 76.03 | 325.46 | 325.46 | 330.13 | 4.67 | 100% | 77.78 | 41.04 | 2.01 |
| 2 | FR | 70.21 | 372.05 | 372.05 | 400.15 | 28.1 | 100% | 77.75 | 81.46 | 10.76 |
| 3 | IT | 70.26 | 400.43 | 400.43 | 420.49 | 20.06 | 100% | 77.55 | 76.77 | 9.52 |
| 4 | DE | 73.71 | 383.94 | 383.94 | 387.86 | 3.92 | 100% | 76.72 | 43.31 | 11.29 |
| 5 | FR | 73.19 | 388.73 | 388.73 | 394.32 | 5.59 | 100% | 75.12 | 35.51 | 9.34 |
| 6 | NL | 72.49 | 392.29 | 392.29 | 400.88 | 8.59 | 100% | 74.52 | 34.59 | 9.22 |
| 7 | NL | 71.76 | 382.27 | 382.27 | 397.32 | 15.05 | 100% | 74.38 | 36.08 | 8.48 |
| 8 | NL | 70.58 | 371.95 | 371.95 | 397.45 | 25.5 | 100% | 73.66 | 36.03 | 9.36 |
| 9 | CZ | 69.76 | 462.53 | 462.53 | 472.05 | 9.52 | 100% | 72.14 | 31.18 | 6.06 |
| 10 | NL | 68.13 | 427.56 | 427.56 | 455.43 | 27.88 | 100% | 71.86 | 34.36 | 7.52 |
| 11 | DE | 69.84 | 396.23 | 396.23 | 420.23 | 23.99 | 100% | 71.81 | 29.62 | 9.04 |
| 12 | GB | 73.07 | 395.91 | 395.91 | 400.67 | 4.76 | 100% | 71.59 | 22.66 | 9.36 |
| 13 | RO | 68.51 | 542.43 | 542.43 | 545.23 | 2.8 | 100% | 70.60 | 28.07 | 6.11 |
| 14 | TR | 69.00 | 515.11 | 515.11 | 519.6 | 4.48 | 100% | 70.58 | 26.98 | 5.21 |
| 15 | FI | 61.80 | 429.94 | 429.94 | 525.8 | 95.87 | 100% | 67.18 | 30.41 | 8.41 |
| 16 | NL | 59.77 | 602.64 | 602.64 | 657.51 | 54.87 | 100% | 66.86 | 34.43 | 7.59 |
| 17 | DE | 58.95 | 562.79 | 562.79 | 640.59 | 77.8 | 100% | 66.25 | 33.84 | 8.77 |
| 18 | ES | 59.47 | 645.1 | 645.1 | 692.18 | 47.08 | 100% | 63.33 | 22.39 | 5.54 |
| 19 | GB | 45.90 | 911.07 | 911.07 | 1126.48 | 215.41 | 100% | 46.06 | 8.62 | 1.50 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 24 | 24 | 2 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 65 | 25 | 5 | 1 | 0 | 0.0% | OK |
| rtwo2/top.txt | 559 | 142 | 73 | 9 | 5 | 3.5% | OK |
| pourih/verified.txt | 841 | 45 | 25 | 1 | 1 | 2.2% | OK |
| miladtahanian/sub.txt | 192 | 63 | 3 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 119 | 18 | 5 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 73 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 124 | 58 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 620 | 14 | 7 | 1 | 1 | 7.1% | OK |
| Au1rxx/v2ray-base64.txt | 1672 | 25 | 8 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2008 | 58 | 26 | 8 | 3 | 5.2% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 8120 | 474 | 5 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 228 | 1 | 1 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 229 | 86 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2276 | 187 | 8 | 0 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 283 | 32 | 3 | 1 | 1 | 3.1% | OK |
| liketolivefree/sub.txt | 361 | 64 | 5 | 1 | 1 | 1.6% | OK |
| radarhub.top/vless.txt | 615 | 103 | 9 | 1 | 0 | 0.0% | OK |
| mheidari98/vless | 7847 | 3838 | 97 | 11 | 6 | 0.2% | OK |
| hamedcode/vless.txt | 6157 | 281 | 4 | 1 | 1 | 0.4% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 612 | 30 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt