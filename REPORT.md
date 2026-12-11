# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/48752697942
- **Date UTC:** 2026-12-11 09:28
- **Duration:** 10.36 min
- **Runtime Budget:** 10.36 / 90.0 min (11.5%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=397, ws_non_443=1125
- TCP precheck: dropped=786 (reachable endpoints: 3244/3698 in 11.74s)
- Tested: 5120
- Alive: 407
- Allowed country: 284
- Iran alive: 0
- Gemini pass: 113
- Quality fail: 24 (dl=13, jitter=6, ka=5)
- Sustained fail: 1 (drop=1)
- Low score reject: 15
- Egress IP dedup: 9
- GreyNoise reject: 1
- Timeouts: 1418 (ping=1413, xray_port=0, gemini=5, in-flight=0)
- Xray config errors: 79 | Ping conn errors: 3145
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 63 (Gemini: 63, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 808.68 ms
- Median P95: 1164.37 ms
- Median jitter: 152.12 ms
- Mean probe success rate: 82.6%
- Mean Gemini quality score: 63.43

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3145 |
| PING_TIMEOUT | 1413 |
| GEMINI_BLOCKED | 160 |
| OTHER_COUNTRY | 123 |
| PASS_GEMINI | 88 |
| XRAY_CONFIG_ERROR | 79 |
| HIGH_JITTER | 76 |
| GEMINI_QFAIL | 24 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_TIMEOUT | 5 |
| GEMINI_SUSTAIN_FAIL | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 77 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 1 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 28 |
| vless | reality | tcp | other | 14 |
| vless | reality | xhttp | other | 6 |
| vless | tls | ws | 443 | 4 |
| vless | reality | grpc | 443 | 3 |
| vmess | tls | tcp | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | tls | xhttp | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | tls | grpc | other | 1 |
| vless | tls | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 89.45 | 99.77 | 99.77 | 105.02 | 5.26 | 100% |
| 2 | US | 83.76 | 99.31 | 99.31 | 140.84 | 41.53 | 100% |
| 3 | US | 80.60 | 240.38 | 240.38 | 243.36 | 2.98 | 100% |
| 4 | US | 80.30 | 144.17 | 144.17 | 187.08 | 42.91 | 100% |
| 5 | US | 80.07 | 95.06 | 95.06 | 177.04 | 81.98 | 100% |
| 6 | US | 80.04 | 62.42 | 62.42 | 181.98 | 119.56 | 100% |
| 7 | US | 79.58 | 265.21 | 265.21 | 266.77 | 1.56 | 100% |
| 8 | US | 78.61 | 173.74 | 173.74 | 214.47 | 40.73 | 100% |
| 9 | CA | 74.98 | 350.95 | 350.95 | 355.32 | 4.37 | 100% |
| 10 | US | 74.66 | 252.5 | 252.5 | 288.44 | 35.95 | 100% |
| 11 | US | 72.64 | 293.95 | 293.95 | 329.56 | 35.61 | 100% |
| 12 | US | 72.15 | 207.97 | 207.97 | 295.79 | 87.82 | 100% |
| 13 | US | 71.90 | 318.89 | 318.89 | 351.28 | 32.4 | 100% |
| 14 | US | 70.79 | 248.05 | 248.05 | 325.34 | 77.3 | 100% |
| 15 | US | 68.47 | 160.97 | 160.97 | 380.27 | 219.3 | 100% |
| 16 | US | 68.31 | 328.89 | 328.89 | 390.48 | 61.59 | 100% |
| 17 | DE | 67.78 | 575.28 | 575.28 | 577.06 | 1.77 | 100% |
| 18 | DE | 67.50 | 557.61 | 557.61 | 563.31 | 5.7 | 100% |
| 19 | DE | 67.33 | 569.63 | 569.63 | 574.46 | 4.83 | 100% |
| 20 | DE | 66.88 | 589.49 | 589.49 | 593.78 | 4.29 | 100% |
| 21 | DE | 66.83 | 574.5 | 574.5 | 581.25 | 6.75 | 100% |
| 22 | FR | 66.70 | 592.24 | 592.24 | 597.09 | 4.86 | 100% |
| 23 | DE | 66.24 | 604.83 | 604.83 | 610.35 | 5.52 | 100% |
| 24 | NL | 66.07 | 587.94 | 587.94 | 596.82 | 8.88 | 100% |
| 25 | FI | 65.55 | 638.82 | 638.82 | 643.35 | 4.52 | 100% |
| 26 | NL | 65.52 | 565.41 | 565.41 | 581.2 | 15.79 | 100% |
| 27 | FI | 65.25 | 639.57 | 639.57 | 645.59 | 6.02 | 100% |
| 28 | FI | 64.57 | 650.43 | 650.43 | 658.7 | 8.26 | 100% |
| 29 | FI | 64.37 | 661.69 | 661.69 | 669.54 | 7.85 | 100% |
| 30 | FI | 64.22 | 653.23 | 653.23 | 663.09 | 9.86 | 100% |
| 31 | FI | 63.38 | 660.8 | 660.8 | 674.5 | 13.7 | 100% |
| 32 | FR | 62.47 | 521.76 | 521.76 | 571.91 | 50.14 | 100% |
| 33 | DE | 62.13 | 572.5 | 572.5 | 612.15 | 39.65 | 100% |
| 34 | SE | 62.09 | 708.02 | 708.02 | 722.95 | 14.94 | 100% |
| 35 | CH | 62.08 | 679.73 | 679.73 | 698.89 | 19.16 | 100% |
| 36 | NL | 61.77 | 650.42 | 650.42 | 676.68 | 26.25 | 100% |
| 37 | SG | 60.99 | 779.81 | 779.81 | 792.14 | 12.33 | 100% |
| 38 | SG | 60.71 | 729.45 | 729.45 | 750.32 | 20.87 | 100% |
| 39 | DE | 60.33 | 657.37 | 657.37 | 693.82 | 36.45 | 100% |
| 40 | DE | 60.28 | 611.02 | 611.02 | 633.55 | 22.53 | 80% |
| 41 | DE | 60.19 | 599.54 | 599.54 | 650.84 | 51.3 | 100% |
| 42 | SG | 60.03 | 742.7 | 742.7 | 766.42 | 23.72 | 100% |
| 43 | FR | 58.54 | 556.12 | 556.12 | 642.34 | 86.23 | 100% |
| 44 | NL | 57.58 | 296.18 | 296.18 | 690.79 | 394.6 | 100% |
| 45 | TR | 56.80 | 712.85 | 712.85 | 771.73 | 58.88 | 100% |
| 46 | SG | 55.91 | 820.8 | 820.8 | 866.1 | 45.31 | 100% |
| 47 | SE | 55.83 | 1154.9 | 1154.9 | 1162.66 | 7.77 | 100% |
| 48 | NL | 55.53 | 311.14 | 311.14 | 801.61 | 490.46 | 100% |
| 49 | US | 55.12 | 903.75 | 903.75 | 942.68 | 38.93 | 100% |
| 50 | FR | 54.77 | 357.39 | 357.39 | 782.85 | 425.46 | 100% |
| 51 | US | 54.22 | 831.22 | 831.22 | 892.72 | 61.5 | 100% |
| 52 | DE | 53.80 | 983.28 | 983.28 | 1022.67 | 39.39 | 100% |
| 53 | SG | 53.75 | 759.79 | 759.79 | 846.19 | 86.4 | 100% |
| 54 | FI | 53.39 | 918.04 | 918.04 | 944.42 | 26.38 | 80% |
| 55 | DE | 52.86 | 950.98 | 950.98 | 1004.91 | 53.93 | 100% |
| 56 | NL | 52.44 | 809.73 | 809.73 | 901.7 | 91.96 | 100% |
| 57 | DE | 52.34 | 812.41 | 812.41 | 865.23 | 52.82 | 80% |
| 58 | NL | 49.22 | 1098.71 | 1098.71 | 1171.65 | 72.94 | 100% |
| 59 | NL | 48.76 | 1090.21 | 1090.21 | 1171.42 | 81.21 | 100% |
| 60 | GB | 48.09 | 749.69 | 749.69 | 988.46 | 238.77 | 100% |
| 61 | NL | 47.32 | 609.28 | 609.28 | 1067.67 | 458.4 | 100% |
| 62 | SG | 47.32 | 1186.51 | 1186.51 | 1271.51 | 85.0 | 100% |
| 63 | NL | 45.04 | 789.17 | 789.17 | 1154.5 | 365.33 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 116 | 59 | 39 | 13 | 10 | 16.9% | OK |
| miladtahanian/sub.txt | 667 | 612 | 18 | 9 | 1 | 0.2% | OK |
| R3ZARAHIMI/Original-Configs.txt | 137 | 62 | 11 | 3 | 2 | 3.2% | OK |
| roosterkid/V2RAY_RAW.txt | 32 | 8 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 126 | 63 | 4 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 3 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 93 | 32 | 16 | 6 | 4 | 12.5% | OK |
| Au1rxx/v2ray-base64.txt | 1301 | 123 | 45 | 11 | 6 | 4.9% | OK |
| 0xRadikal/configs.txt | 725 | 76 | 46 | 15 | 9 | 11.8% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5921 | 477 | 16 | 3 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 87 | 1 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 53 | 37 | 4 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2338 | 380 | 18 | 4 | 2 | 0.5% | OK |
| Farid-Karimi/mixed_iran.txt | 860 | 147 | 14 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 65 | 40 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1556 | 514 | 9 | 1 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 1158 | 544 | 30 | 8 | 1 | 0.2% | OK |
| mheidari98/vless | 8893 | 4190 | 131 | 39 | 26 | 0.6% | OK |
| mehrtat/vless.txt | 75 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt