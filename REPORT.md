# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47495048631
- **Date UTC:** 2026-12-05 07:48
- **Duration:** 10.54 min
- **Runtime Budget:** 10.54 / 90.0 min (11.7%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=408, ws_non_443=840
- TCP precheck: dropped=556 (reachable endpoints: 3075/3446 in 11.36s)
- Tested: 4774
- Alive: 576
- Allowed country: 451
- Iran alive: 0
- Gemini pass: 124
- Quality fail: 45 (dl=5, jitter=10, ka=29, up=1)
- Sustained fail: 4 (drop=4)
- Low score reject: 7
- Egress IP dedup: 9
- GreyNoise reject: 0
- Timeouts: 1398 (ping=1386, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 78 | Ping conn errors: 2669
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 59 (Gemini: 59, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 817.77 ms
- Median P95: 1031.37 ms
- Median jitter: 88.33 ms
- Mean probe success rate: 84.2%
- Mean Gemini quality score: 62.28

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2669 |
| PING_TIMEOUT | 1386 |
| GEMINI_BLOCKED | 306 |
| OTHER_COUNTRY | 125 |
| XRAY_CONFIG_ERROR | 78 |
| PASS_GEMINI | 75 |
| HIGH_JITTER | 65 |
| GEMINI_QFAIL | 45 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_NET_ERR_35 | 9 |
| GEMINI_SUSTAIN_FAIL | 4 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 72 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 18 |
| vless | tls | ws | 443 | 14 |
| vless | reality | tcp | other | 11 |
| vless | tls | xhttp | 443 | 5 |
| vless | reality | grpc | other | 3 |
| vmess | tls | tcp | other | 2 |
| vless | reality | grpc | 443 | 2 |
| vless | reality | xhttp | 443 | 1 |
| vless | reality | xhttp | other | 1 |
| vless | tls | grpc | 443 | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 91.19 | 78.35 | 78.35 | 83.74 | 5.39 | 100% |
| 2 | US | 82.54 | 68.88 | 68.88 | 146.64 | 77.76 | 100% |
| 3 | US | 82.28 | 200.16 | 200.16 | 206.3 | 6.14 | 100% |
| 4 | US | 80.28 | 245.44 | 245.44 | 248.64 | 3.2 | 100% |
| 5 | US | 80.14 | 61.79 | 61.79 | 180.6 | 118.8 | 100% |
| 6 | US | 76.96 | 63.36 | 63.36 | 240.11 | 176.75 | 100% |
| 7 | US | 76.50 | 326.29 | 326.29 | 328.49 | 2.2 | 100% |
| 8 | GB | 74.75 | 351.5 | 351.5 | 356.9 | 5.4 | 100% |
| 9 | US | 73.14 | 317.88 | 317.88 | 341.55 | 23.68 | 100% |
| 10 | US | 70.92 | 184.46 | 184.46 | 313.32 | 128.86 | 100% |
| 11 | GB | 67.38 | 601.83 | 601.83 | 602.01 | 0.17 | 100% |
| 12 | NL | 66.73 | 585.63 | 585.63 | 591.25 | 5.62 | 100% |
| 13 | GB | 65.92 | 533.9 | 533.9 | 552.98 | 19.08 | 100% |
| 14 | FI | 65.92 | 630.05 | 630.05 | 633.84 | 3.79 | 100% |
| 15 | FR | 65.50 | 605.6 | 605.6 | 615.02 | 9.42 | 100% |
| 16 | DE | 65.45 | 619.69 | 619.69 | 627.36 | 7.68 | 100% |
| 17 | NL | 65.33 | 653.85 | 653.85 | 657.59 | 3.75 | 100% |
| 18 | SE | 65.32 | 614.14 | 614.14 | 623.32 | 9.18 | 100% |
| 19 | DE | 65.03 | 648.22 | 648.22 | 654.28 | 6.06 | 100% |
| 20 | NL | 64.44 | 546.49 | 546.49 | 573.33 | 26.85 | 100% |
| 21 | AU | 64.14 | 603.63 | 603.63 | 621.61 | 17.98 | 100% |
| 22 | DE | 64.00 | 689.23 | 689.23 | 695.57 | 6.35 | 100% |
| 23 | FR | 63.97 | 613.45 | 613.45 | 630.89 | 17.43 | 100% |
| 24 | US | 62.94 | 250.58 | 250.58 | 493.54 | 242.96 | 100% |
| 25 | DE | 62.73 | 624.06 | 624.06 | 648.07 | 24.01 | 100% |
| 26 | DE | 62.35 | 738.11 | 738.11 | 747.56 | 9.45 | 100% |
| 27 | US | 62.13 | 189.83 | 189.83 | 603.88 | 414.06 | 100% |
| 28 | DE | 61.90 | 638.01 | 638.01 | 665.54 | 27.53 | 100% |
| 29 | SG | 61.20 | 776.95 | 776.95 | 788.41 | 11.46 | 100% |
| 30 | DE | 60.77 | 633.04 | 633.04 | 670.74 | 37.71 | 100% |
| 31 | FI | 60.32 | 795.63 | 795.63 | 810.17 | 14.54 | 100% |
| 32 | SG | 60.20 | 749.75 | 749.75 | 771.23 | 21.47 | 100% |
| 33 | DE | 60.20 | 780.01 | 780.01 | 797.3 | 17.29 | 100% |
| 34 | FI | 59.62 | 670.37 | 670.37 | 710.32 | 39.95 | 100% |
| 35 | DE | 59.34 | 709.74 | 709.74 | 744.36 | 34.62 | 100% |
| 36 | DE | 58.86 | 729.81 | 729.81 | 764.83 | 35.02 | 100% |
| 37 | NL | 58.82 | 855.04 | 855.04 | 872.03 | 17.0 | 100% |
| 38 | DE | 58.38 | 779.39 | 779.39 | 809.87 | 30.48 | 100% |
| 39 | DE | 57.57 | 764.7 | 764.7 | 804.63 | 39.93 | 100% |
| 40 | FR | 57.34 | 521.57 | 521.57 | 645.52 | 123.95 | 100% |
| 41 | DE | 57.31 | 293.77 | 293.77 | 710.28 | 416.5 | 100% |
| 42 | NL | 56.60 | 659.06 | 659.06 | 735.65 | 76.59 | 100% |
| 43 | FR | 55.64 | 774.11 | 774.11 | 831.77 | 57.66 | 100% |
| 44 | DE | 55.04 | 335.78 | 335.78 | 795.11 | 459.33 | 100% |
| 45 | DE | 54.88 | 955.5 | 955.5 | 989.15 | 33.65 | 100% |
| 46 | FI | 54.30 | 349.89 | 349.89 | 826.19 | 476.3 | 100% |
| 47 | FI | 54.12 | 351.16 | 351.16 | 837.9 | 486.74 | 100% |
| 48 | DE | 54.12 | 719.56 | 719.56 | 813.32 | 93.75 | 100% |
| 49 | SE | 53.99 | 738.36 | 738.36 | 827.82 | 89.46 | 100% |
| 50 | SE | 53.58 | 399.48 | 399.48 | 809.66 | 410.18 | 100% |
| 51 | DE | 53.35 | 678.19 | 678.19 | 752.21 | 74.02 | 80% |
| 52 | GB | 53.26 | 677.81 | 677.81 | 804.77 | 126.96 | 100% |
| 53 | NL | 52.90 | 659.59 | 659.59 | 803.91 | 144.31 | 100% |
| 54 | SG | 52.88 | 1171.28 | 1171.28 | 1197.09 | 25.81 | 100% |
| 55 | FI | 52.80 | 383.44 | 383.44 | 887.69 | 504.24 | 100% |
| 56 | DE | 52.74 | 698.77 | 698.77 | 826.93 | 128.16 | 100% |
| 57 | SG | 50.11 | 1190.92 | 1190.92 | 1239.36 | 48.43 | 100% |
| 58 | DE | 47.32 | 767.5 | 767.5 | 1025.36 | 257.86 | 100% |
| 59 | DE | 47.06 | 988.12 | 988.12 | 1130.22 | 142.11 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 182 | 83 | 34 | 10 | 8 | 9.6% | OK |
| miladtahanian/sub.txt | 168 | 125 | 19 | 9 | 2 | 1.6% | OK |
| R3ZARAHIMI/Original-Configs.txt | 118 | 39 | 11 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 47 | 10 | 3 | 1 | 1 | 10.0% | OK |
| MahanKenway/vless.txt | 140 | 57 | 8 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 110 | 48 | 17 | 3 | 2 | 4.2% | OK |
| Au1rxx/v2ray-base64.txt | 1367 | 110 | 33 | 1 | 1 | 0.9% | OK |
| 0xRadikal/configs.txt | 853 | 131 | 85 | 23 | 19 | 14.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5714 | 467 | 7 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 87 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 209 | 99 | 3 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2261 | 333 | 21 | 2 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 538 | 100 | 25 | 3 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 68 | 9 | 4 | 2 | 2.9% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1270 | 450 | 62 | 5 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1123 | 474 | 60 | 31 | 10 | 2.1% | OK |
| mheidari98/vless | 8211 | 3920 | 179 | 31 | 14 | 0.4% | OK |
| mehrtat/vless.txt | 75 | 1 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt