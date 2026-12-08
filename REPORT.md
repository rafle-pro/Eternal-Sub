# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/48013190435
- **Date UTC:** 2026-12-08 07:54
- **Duration:** 9.75 min
- **Runtime Budget:** 9.75 / 90.0 min (10.8%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=413, ws_non_443=936
- TCP precheck: dropped=528 (reachable endpoints: 3203/3601 in 12.61s)
- Tested: 4936
- Alive: 560
- Allowed country: 405
- Iran alive: 0
- Gemini pass: 165
- Quality fail: 74 (dl=5, jitter=23, ka=46)
- Sustained fail: 3 (drop=3)
- Low score reject: 8
- Egress IP dedup: 15
- GreyNoise reject: 0
- Timeouts: 1391 (ping=1384, xray_port=0, gemini=7, in-flight=0)
- Xray config errors: 83 | Ping conn errors: 2840
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 65 (Gemini: 65, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 639.82 ms
- Median P95: 834.4 ms
- Median jitter: 79.42 ms
- Mean probe success rate: 85.8%
- Mean Gemini quality score: 64.9

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2840 |
| PING_TIMEOUT | 1384 |
| GEMINI_BLOCKED | 227 |
| OTHER_COUNTRY | 155 |
| PASS_GEMINI | 88 |
| XRAY_CONFIG_ERROR | 83 |
| GEMINI_QFAIL | 74 |
| HIGH_JITTER | 69 |
| GEMINI_TIMEOUT | 7 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_SUSTAIN_FAIL | 3 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 77 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 23 |
| vless | reality | tcp | other | 12 |
| vless | tls | ws | 443 | 8 |
| vless | reality | xhttp | other | 6 |
| vless | reality | grpc | other | 5 |
| vless | reality | grpc | 443 | 4 |
| vless | tls | xhttp | other | 2 |
| vless | tls | xhttp | 443 | 2 |
| vless | reality | xhttp | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| vless | tls | httpupgrade | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 85.05 | 120.78 | 120.78 | 141.34 | 20.56 | 100% |
| 2 | US | 84.90 | 175.81 | 175.81 | 176.68 | 0.86 | 100% |
| 3 | US | 84.24 | 66.32 | 66.32 | 127.99 | 61.67 | 100% |
| 4 | CA | 81.04 | 151.99 | 151.99 | 184.83 | 32.84 | 100% |
| 5 | US | 78.91 | 242.24 | 242.24 | 253.49 | 11.25 | 100% |
| 6 | US | 78.75 | 267.1 | 267.1 | 272.23 | 5.12 | 100% |
| 7 | US | 78.52 | 185.35 | 185.35 | 220.93 | 35.57 | 100% |
| 8 | US | 77.53 | 302.43 | 302.43 | 304.95 | 2.52 | 100% |
| 9 | CA | 75.41 | 113.32 | 113.32 | 244.41 | 131.09 | 100% |
| 10 | US | 74.81 | 290.86 | 290.86 | 311.83 | 20.96 | 100% |
| 11 | FR | 74.27 | 373.64 | 373.64 | 376.82 | 3.18 | 100% |
| 12 | DE | 74.15 | 377.49 | 377.49 | 380.48 | 2.99 | 100% |
| 13 | US | 74.07 | 88.47 | 88.47 | 287.49 | 199.02 | 100% |
| 14 | NL | 73.86 | 362.53 | 362.53 | 370.16 | 7.63 | 100% |
| 15 | NL | 73.37 | 360.9 | 360.9 | 371.61 | 10.71 | 100% |
| 16 | DE | 71.97 | 423.09 | 423.09 | 428.25 | 5.16 | 100% |
| 17 | FR | 71.75 | 373.34 | 373.34 | 390.61 | 17.27 | 100% |
| 18 | DE | 71.54 | 393.07 | 393.07 | 406.86 | 13.79 | 100% |
| 19 | US | 71.21 | 252.53 | 252.53 | 321.92 | 69.39 | 100% |
| 20 | FI | 71.00 | 454.33 | 454.33 | 458.74 | 4.4 | 100% |
| 21 | DE | 70.95 | 462.39 | 462.39 | 465.65 | 3.26 | 100% |
| 22 | CH | 70.88 | 449.49 | 449.49 | 455.41 | 5.91 | 100% |
| 23 | SE | 70.76 | 458.09 | 458.09 | 463.05 | 4.96 | 100% |
| 24 | NL | 70.63 | 395.94 | 395.94 | 414.7 | 18.76 | 100% |
| 25 | DE | 69.54 | 427.11 | 427.11 | 445.42 | 18.31 | 100% |
| 26 | FI | 69.25 | 485.4 | 485.4 | 493.57 | 8.17 | 100% |
| 27 | DE | 69.09 | 413.93 | 413.93 | 438.49 | 24.55 | 100% |
| 28 | DE | 68.60 | 415.21 | 415.21 | 442.95 | 27.75 | 100% |
| 29 | DE | 67.02 | 441.3 | 441.3 | 473.97 | 32.68 | 100% |
| 30 | TR | 66.46 | 533.89 | 533.89 | 549.55 | 15.66 | 100% |
| 31 | TR | 66.19 | 537.25 | 537.25 | 553.94 | 16.69 | 100% |
| 32 | DE | 65.03 | 459.06 | 459.06 | 503.63 | 44.57 | 100% |
| 33 | US | 64.34 | 328.65 | 328.65 | 446.84 | 118.19 | 100% |
| 34 | FR | 64.31 | 271.55 | 271.55 | 382.67 | 111.12 | 80% |
| 35 | US | 63.76 | 156.94 | 156.94 | 580.25 | 423.31 | 100% |
| 36 | DE | 63.65 | 479.7 | 479.7 | 531.1 | 51.39 | 100% |
| 37 | NL | 62.90 | 232.78 | 232.78 | 508.59 | 275.81 | 100% |
| 38 | DE | 62.81 | 450.53 | 450.53 | 522.28 | 71.75 | 100% |
| 39 | DE | 62.52 | 762.13 | 762.13 | 767.84 | 5.7 | 100% |
| 40 | NL | 62.17 | 224.82 | 224.82 | 547.49 | 322.66 | 100% |
| 41 | DE | 62.15 | 444.34 | 444.34 | 527.77 | 83.43 | 100% |
| 42 | DE | 62.01 | 684.87 | 684.87 | 703.72 | 18.85 | 100% |
| 43 | DE | 61.68 | 456.8 | 456.8 | 541.0 | 84.19 | 100% |
| 44 | FI | 59.55 | 270.77 | 270.77 | 616.88 | 346.11 | 100% |
| 45 | AU | 58.83 | 800.24 | 800.24 | 824.19 | 23.95 | 100% |
| 46 | NL | 58.38 | 675.74 | 675.74 | 726.48 | 50.73 | 100% |
| 47 | SG | 57.92 | 968.39 | 968.39 | 979.13 | 10.74 | 100% |
| 48 | DE | 57.63 | 472.95 | 472.95 | 622.58 | 149.64 | 100% |
| 49 | SE | 57.14 | 897.52 | 897.52 | 920.91 | 23.39 | 100% |
| 50 | DE | 55.87 | 641.33 | 641.33 | 735.15 | 93.82 | 100% |
| 51 | DE | 55.16 | 396.21 | 396.21 | 600.72 | 204.51 | 80% |
| 52 | US | 54.59 | 436.2 | 436.2 | 726.23 | 290.04 | 100% |
| 53 | SG | 54.02 | 949.63 | 949.63 | 991.86 | 42.22 | 100% |
| 54 | TR | 53.83 | 749.45 | 749.45 | 837.97 | 88.53 | 100% |
| 55 | TR | 53.44 | 858.74 | 858.74 | 923.83 | 65.09 | 100% |
| 56 | SG | 52.98 | 989.04 | 989.04 | 1035.56 | 46.52 | 100% |
| 57 | GB | 51.82 | 368.77 | 368.77 | 1005.07 | 636.31 | 100% |
| 58 | NL | 51.41 | 769.61 | 769.61 | 895.41 | 125.79 | 100% |
| 59 | FR | 51.32 | 381.36 | 381.36 | 1027.61 | 646.25 | 100% |
| 60 | FR | 50.33 | 863.48 | 863.48 | 928.92 | 65.44 | 80% |
| 61 | SG | 50.08 | 948.38 | 948.38 | 1040.59 | 92.21 | 100% |
| 62 | FI | 49.63 | 512.15 | 512.15 | 970.84 | 458.68 | 100% |
| 63 | FR | 48.22 | 490.91 | 490.91 | 1134.04 | 643.13 | 100% |
| 64 | DE | 47.50 | 541.81 | 541.81 | 889.56 | 347.75 | 80% |
| 65 | US | 45.97 | 954.37 | 954.37 | 1143.3 | 188.93 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 124 | 47 | 28 | 8 | 3 | 6.4% | OK |
| miladtahanian/sub.txt | 199 | 151 | 25 | 18 | 1 | 0.7% | OK |
| R3ZARAHIMI/Original-Configs.txt | 125 | 47 | 17 | 4 | 1 | 2.1% | OK |
| roosterkid/V2RAY_RAW.txt | 33 | 7 | 1 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 125 | 55 | 6 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 80 | 35 | 15 | 5 | 4 | 11.4% | OK |
| Au1rxx/v2ray-base64.txt | 1389 | 87 | 31 | 3 | 2 | 2.3% | OK |
| 0xRadikal/configs.txt | 805 | 117 | 72 | 19 | 9 | 7.7% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5810 | 511 | 16 | 4 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 85 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 203 | 81 | 5 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2303 | 405 | 34 | 3 | 2 | 0.5% | OK |
| Farid-Karimi/mixed_iran.txt | 779 | 167 | 41 | 17 | 1 | 0.6% | OK |
| liketolivefree/sub.txt | 119 | 67 | 32 | 5 | 3 | 4.5% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1433 | 490 | 10 | 3 | 2 | 0.4% | OK |
| radarhub.top/vless.txt | 1210 | 471 | 60 | 31 | 10 | 2.1% | OK |
| mheidari98/vless | 8491 | 4012 | 166 | 44 | 26 | 0.6% | OK |
| mehrtat/vless.txt | 84 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt