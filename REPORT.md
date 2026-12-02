# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46962525649
- **Date UTC:** 2026-12-02 20:32
- **Duration:** 10.15 min
- **Runtime Budget:** 10.15 / 90.0 min (11.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=493, ws_non_443=697
- TCP precheck: dropped=637 (reachable endpoints: 2878/3355 in 13.47s)
- Tested: 4925
- Alive: 637
- Allowed country: 458
- Iran alive: 0
- Gemini pass: 118
- Quality fail: 28 (dl=6, jitter=5, ka=13, up=4)
- Sustained fail: 11 (drop=11)
- Low score reject: 10
- Egress IP dedup: 22
- GreyNoise reject: 0
- Timeouts: 1499 (ping=1485, xray_port=0, gemini=14, in-flight=0)
- Xray config errors: 81 | Ping conn errors: 2640
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 47 (Gemini: 47, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 678.42 ms
- Median P95: 930.23 ms
- Median jitter: 148.77 ms
- Mean probe success rate: 87.3%
- Mean Gemini quality score: 62.63

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2640 |
| PING_TIMEOUT | 1485 |
| GEMINI_BLOCKED | 318 |
| OTHER_COUNTRY | 179 |
| HIGH_JITTER | 82 |
| XRAY_CONFIG_ERROR | 81 |
| PASS_GEMINI | 79 |
| GEMINI_QFAIL | 28 |
| GEMINI_TIMEOUT | 14 |
| GEMINI_SUSTAIN_FAIL | 11 |
| GEMINI_NET_ERR_35 | 7 |
| GEMINI_NET_ERR_60 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 77 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 18 |
| vless | tls | xhttp | 443 | 6 |
| vless | reality | tcp | other | 5 |
| vmess | tls | tcp | other | 3 |
| vless | reality | xhttp | other | 3 |
| vless | reality | grpc | 443 | 3 |
| vless | reality | grpc | other | 2 |
| vless | tls | tcp | other | 2 |
| vless | tls | tcp | 443 | 2 |
| vless | tls | xhttp | other | 1 |
| vless | reality | xhttp | 443 | 1 |
| trojan | tls | ws | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 79.06 | 261.72 | 261.72 | 266.69 | 4.96 | 100% |
| 2 | US | 75.10 | 249.71 | 249.71 | 283.39 | 33.68 | 100% |
| 3 | NL | 74.52 | 366.79 | 366.79 | 370.14 | 3.36 | 100% |
| 4 | DE | 73.53 | 375.84 | 375.84 | 382.37 | 6.52 | 100% |
| 5 | US | 73.14 | 268.66 | 268.66 | 310.39 | 41.72 | 100% |
| 6 | FR | 72.43 | 379.47 | 379.47 | 391.19 | 11.72 | 100% |
| 7 | NL | 71.84 | 359.23 | 359.23 | 379.67 | 20.44 | 100% |
| 8 | NL | 71.64 | 402.22 | 402.22 | 413.43 | 11.2 | 100% |
| 9 | DE | 71.40 | 432.98 | 432.98 | 439.24 | 6.25 | 100% |
| 10 | US | 70.68 | 362.4 | 362.4 | 389.91 | 27.51 | 100% |
| 11 | NL | 70.47 | 455.06 | 455.06 | 462.12 | 7.06 | 100% |
| 12 | GB | 70.05 | 462.73 | 462.73 | 470.62 | 7.89 | 100% |
| 13 | FR | 69.29 | 394.72 | 394.72 | 423.04 | 28.32 | 100% |
| 14 | DE | 69.08 | 379.1 | 379.1 | 413.77 | 34.68 | 100% |
| 15 | DE | 67.61 | 453.58 | 453.58 | 478.61 | 25.03 | 100% |
| 16 | US | 67.46 | 320.18 | 320.18 | 396.25 | 76.07 | 100% |
| 17 | DE | 65.78 | 411.69 | 411.69 | 465.13 | 53.44 | 100% |
| 18 | NL | 65.66 | 462.82 | 462.82 | 500.67 | 37.84 | 100% |
| 19 | DE | 65.05 | 311.4 | 311.4 | 430.13 | 118.73 | 100% |
| 20 | DE | 64.47 | 204.32 | 204.32 | 475.41 | 271.09 | 100% |
| 21 | NL | 64.26 | 210.2 | 210.2 | 477.55 | 267.35 | 100% |
| 22 | FR | 64.22 | 640.11 | 640.11 | 651.84 | 11.74 | 100% |
| 23 | FR | 63.74 | 346.41 | 346.41 | 462.25 | 115.84 | 100% |
| 24 | US | 61.92 | 410.47 | 410.47 | 515.62 | 105.16 | 100% |
| 25 | FR | 61.78 | 743.02 | 743.02 | 755.19 | 12.16 | 100% |
| 26 | US | 60.94 | 369.98 | 369.98 | 524.68 | 154.7 | 100% |
| 27 | NL | 60.92 | 269.99 | 269.99 | 555.55 | 285.56 | 100% |
| 28 | FI | 60.54 | 459.15 | 459.15 | 559.63 | 100.48 | 100% |
| 29 | SG | 60.41 | 922.22 | 922.22 | 923.5 | 1.28 | 100% |
| 30 | AU | 60.12 | 783.11 | 783.11 | 800.51 | 17.39 | 100% |
| 31 | NL | 59.91 | 470.26 | 470.26 | 575.31 | 105.05 | 100% |
| 32 | FI | 59.80 | 265.19 | 265.19 | 611.08 | 345.89 | 100% |
| 33 | SG | 59.76 | 929.97 | 929.97 | 933.91 | 3.94 | 100% |
| 34 | DE | 59.23 | 409.33 | 409.33 | 570.77 | 161.44 | 100% |
| 35 | DE | 58.29 | 834.78 | 834.78 | 857.93 | 23.15 | 100% |
| 36 | FI | 57.17 | 543.48 | 543.48 | 658.8 | 115.32 | 100% |
| 37 | DE | 56.96 | 426.41 | 426.41 | 636.56 | 210.15 | 100% |
| 38 | GB | 55.84 | 365.5 | 365.5 | 710.64 | 345.14 | 100% |
| 39 | NL | 55.49 | 438.75 | 438.75 | 593.92 | 155.17 | 80% |
| 40 | FR | 53.24 | 885.82 | 885.82 | 947.59 | 61.77 | 100% |
| 41 | DE | 52.47 | 589.25 | 589.25 | 794.07 | 204.81 | 100% |
| 42 | SG | 51.47 | 796.12 | 796.12 | 910.17 | 114.05 | 100% |
| 43 | FR | 50.11 | 412.75 | 412.75 | 1085.13 | 672.38 | 100% |
| 44 | NL | 48.62 | 540.04 | 540.04 | 1023.61 | 483.56 | 100% |
| 45 | FI | 48.20 | 852.95 | 852.95 | 1021.94 | 168.98 | 100% |
| 46 | BE | 45.05 | 862.05 | 862.05 | 1152.58 | 290.53 | 100% |
| 47 | FI | 45.02 | 650.48 | 650.48 | 1247.62 | 597.15 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 187 | 81 | 34 | 7 | 6 | 7.4% | OK |
| miladtahanian/sub.txt | 190 | 126 | 18 | 11 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 138 | 54 | 12 | 3 | 1 | 1.9% | OK |
| roosterkid/V2RAY_RAW.txt | 20 | 6 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 150 | 59 | 4 | 2 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 78 | 23 | 7 | 3 | 3 | 13.0% | OK |
| Au1rxx/v2ray-base64.txt | 1514 | 191 | 99 | 1 | 1 | 0.5% | OK |
| 0xRadikal/configs.txt | 831 | 99 | 57 | 8 | 5 | 5.1% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5795 | 502 | 25 | 10 | 5 | 1.0% | OK |
| F0rc3Run/proxies.txt | 87 | 3 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 272 | 166 | 2 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2351 | 428 | 47 | 8 | 2 | 0.5% | OK |
| Farid-Karimi/mixed_iran.txt | 491 | 102 | 24 | 8 | 1 | 1.0% | OK |
| liketolivefree/sub.txt | 272 | 104 | 8 | 4 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 432 | 127 | 1 | 1 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1326 | 407 | 53 | 3 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 814 | 178 | 33 | 7 | 2 | 1.1% | OK |
| mheidari98/vless | 8390 | 4030 | 209 | 41 | 20 | 0.5% | OK |
| mehrtat/vless.txt | 68 | 3 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt