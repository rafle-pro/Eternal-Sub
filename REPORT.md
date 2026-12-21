# Github-Gemini — Build Report (v2.6)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50837247374
- **Date UTC:** 2026-12-21 15:48
- **Duration:** 4.4 min
- **Runtime Budget:** 4.4 / 90.0 min (4.9%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=414, ws_non_443=1118, proto=0, grpc=339, ir_domain=511, xray_incompat=14
- TCP precheck: dropped=452 (reachable endpoints: 2500/2884 in 11.0s)
- Tested: 3796
- Alive: 280
- Allowed country: 173
- Iran alive: 0
- Gemini pass: 37
- Quality fail: 15 (dl=2, jitter=12, up=1)
- Sustained fail: 1 (drop=1)
- Low score reject: 0
- Egress IP dedup: 0
- GreyNoise reject: 0
- Timeouts: 1097 (ping=1095, xray_port=0, singbox_port=0, gemini=2, in-flight=0)
- Core config errors: xray=0, sing-box=0 | Ping conn errors: 2344
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 21 (Gemini: 21, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 533.16 ms
- Median P95: 644.55 ms
- Median jitter: 29.26 ms
- Mean probe success rate: 85.2%
- Mean Gemini quality score: 66.99
- Mean Gemini download speed: 36.26 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2344 |
| PING_TIMEOUT | 1095 |
| GEMINI_BLOCKED | 128 |
| OTHER_COUNTRY | 107 |
| HIGH_JITTER | 77 |
| PASS_GEMINI | 21 |
| GEMINI_QFAIL | 15 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_TIMEOUT | 2 |
| GEMINI_SUSTAIN_FAIL | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 10 |
| vless | reality | tcp | other | 3 |
| vless | reality | xhttp | other | 2 |
| vmess | tls | tcp | other | 2 |
| vless | tls | ws | 443 | 2 |
| vmess | tls | xhttp | other | 1 |
| vless | reality | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | FR | 70.43 | 391.76 | 391.76 | 412.85 | 21.09 | 100% | 77.69 | 77.49 | 11.18 |
| 2 | NL | 68.86 | 435.02 | 435.02 | 455.87 | 20.85 | 100% | 76.34 | 70.44 | 3.47 |
| 3 | FR | 74.06 | 373.8 | 373.8 | 377.98 | 4.18 | 100% | 75.85 | 36.57 | 9.11 |
| 4 | NL | 71.13 | 375.6 | 375.6 | 396.32 | 20.72 | 100% | 74.49 | 38.85 | 9.73 |
| 5 | NL | 69.71 | 397.92 | 397.92 | 422.34 | 24.42 | 100% | 73.01 | 35.36 | 8.36 |
| 6 | CH | 70.70 | 411.28 | 411.28 | 425.95 | 14.68 | 100% | 73.00 | 32.46 | 8.39 |
| 7 | CZ | 70.78 | 464.65 | 464.65 | 468.41 | 3.76 | 100% | 72.89 | 31.78 | 7.86 |
| 8 | NL | 68.29 | 432.54 | 432.54 | 458.0 | 25.46 | 100% | 71.90 | 34.10 | 7.19 |
| 9 | DE | 68.93 | 414.88 | 414.88 | 440.3 | 25.42 | 100% | 71.89 | 32.24 | 7.74 |
| 10 | DE | 61.36 | 527.48 | 527.48 | 587.65 | 60.17 | 100% | 71.45 | 64.54 | 8.92 |
| 11 | TR | 69.76 | 518.02 | 518.02 | 518.28 | 0.27 | 100% | 70.93 | 26.62 | 6.66 |
| 12 | ES | 67.83 | 471.32 | 471.32 | 490.75 | 19.43 | 100% | 70.35 | 28.66 | 7.26 |
| 13 | DE | 67.65 | 392.96 | 392.96 | 435.16 | 42.2 | 100% | 70.32 | 28.94 | 8.79 |
| 14 | DE | 66.51 | 519.8 | 519.8 | 537.78 | 17.98 | 100% | 70.18 | 31.12 | 6.80 |
| 15 | NL | 65.58 | 390.3 | 390.3 | 454.64 | 64.33 | 100% | 69.70 | 31.46 | 8.04 |
| 16 | DE | 64.20 | 438.58 | 438.58 | 498.72 | 60.14 | 100% | 69.13 | 32.60 | 8.01 |
| 17 | SE | 66.87 | 594.85 | 594.85 | 598.48 | 3.63 | 100% | 68.97 | 25.88 | 6.13 |
| 18 | FR | 61.58 | 387.49 | 387.49 | 514.04 | 126.55 | 100% | 68.02 | 34.78 | 7.84 |
| 19 | NL | 59.11 | 561.31 | 561.31 | 637.46 | 76.15 | 100% | 65.64 | 30.72 | 7.34 |
| 20 | PL | 61.65 | 612.88 | 612.88 | 647.49 | 34.61 | 100% | 65.28 | 24.16 | 6.96 |
| 21 | PL | 61.79 | 591.99 | 591.99 | 630.05 | 38.07 | 100% | 59.41 | 12.65 | 11.49 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 26 | 26 | 1 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 62 | 18 | 6 | 1 | 1 | 5.6% | OK |
| rtwo2/top.txt | 556 | 138 | 58 | 9 | 7 | 5.1% | OK |
| pourih/verified.txt | 1084 | 208 | 41 | 3 | 1 | 0.5% | OK |
| miladtahanian/sub.txt | 152 | 31 | 7 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 127 | 27 | 8 | 3 | 1 | 3.7% | OK |
| roosterkid/V2RAY_RAW.txt | 57 | 1 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 129 | 60 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 747 | 11 | 4 | 3 | 3 | 27.3% | OK |
| Au1rxx/v2ray-base64.txt | 1649 | 20 | 6 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2095 | 47 | 23 | 3 | 2 | 4.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 8320 | 501 | 6 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 358 | 1 | 1 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 271 | 84 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2210 | 151 | 2 | 1 | 1 | 0.7% | OK |
| Farid-Karimi/mixed_iran.txt | 361 | 29 | 4 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 181 | 49 | 7 | 2 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 541 | 127 | 9 | 0 | 0 | 0.0% | OK |
| mheidari98/vless | 8433 | 4225 | 65 | 9 | 5 | 0.1% | OK |
| hamedcode/vless.txt | 6185 | 261 | 6 | 1 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 629 | 26 | 1 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt