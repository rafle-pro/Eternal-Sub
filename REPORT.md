# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47253736403
- **Date UTC:** 2026-12-04 02:52
- **Duration:** 9.37 min
- **Runtime Budget:** 9.37 / 90.0 min (10.4%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=453, ws_non_443=696
- TCP precheck: dropped=738 (reachable endpoints: 2911/3452 in 16.77s)
- Tested: 4728
- Alive: 731
- Allowed country: 555
- Iran alive: 0
- Gemini pass: 200
- Quality fail: 83 (dl=6, jitter=16, ka=59, up=2)
- Sustained fail: 5 (drop=5)
- Low score reject: 9
- Egress IP dedup: 28
- GreyNoise reject: 0
- Timeouts: 1110 (ping=1103, xray_port=0, gemini=7, in-flight=0)
- Xray config errors: 86 | Ping conn errors: 2732
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 75 (Gemini: 75, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 543.05 ms
- Median P95: 709.07 ms
- Median jitter: 88.31 ms
- Mean probe success rate: 91.6%
- Mean Gemini quality score: 63.04

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2732 |
| PING_TIMEOUT | 1103 |
| GEMINI_BLOCKED | 341 |
| OTHER_COUNTRY | 176 |
| PASS_GEMINI | 112 |
| XRAY_CONFIG_ERROR | 86 |
| GEMINI_QFAIL | 83 |
| HIGH_JITTER | 76 |
| GEMINI_NET_ERR_35 | 7 |
| GEMINI_TIMEOUT | 7 |
| GEMINI_SUSTAIN_FAIL | 5 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 78 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 7 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 36 |
| vless | reality | tcp | 443 | 13 |
| vless | reality | tcp | other | 10 |
| vless | tls | xhttp | 443 | 5 |
| vless | reality | grpc | 443 | 3 |
| vless | tls | tcp | other | 2 |
| vless | reality | grpc | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | tls | xhttp | other | 1 |
| vless | reality | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 84.66 | 156.62 | 156.62 | 164.88 | 8.26 | 100% |
| 2 | US | 82.47 | 136.03 | 136.03 | 166.46 | 30.42 | 100% |
| 3 | US | 77.99 | 213.63 | 213.63 | 240.65 | 27.02 | 100% |
| 4 | US | 77.89 | 172.85 | 172.85 | 220.28 | 47.43 | 100% |
| 5 | US | 76.33 | 304.96 | 304.96 | 313.0 | 8.04 | 100% |
| 6 | US | 75.78 | 108.23 | 108.23 | 239.38 | 131.15 | 100% |
| 7 | US | 74.89 | 309.51 | 309.51 | 324.45 | 14.94 | 100% |
| 8 | NL | 73.80 | 356.9 | 356.9 | 366.13 | 9.23 | 100% |
| 9 | NL | 71.79 | 448.31 | 448.31 | 449.82 | 1.52 | 100% |
| 10 | NL | 71.65 | 391.63 | 391.63 | 405.1 | 13.47 | 100% |
| 11 | US | 71.56 | 236.5 | 236.5 | 311.72 | 75.22 | 100% |
| 12 | CH | 71.53 | 424.89 | 424.89 | 432.02 | 7.13 | 100% |
| 13 | NL | 71.46 | 392.79 | 392.79 | 407.11 | 14.32 | 100% |
| 14 | NL | 70.84 | 438.94 | 438.94 | 447.04 | 8.1 | 100% |
| 15 | DE | 70.73 | 428.07 | 428.07 | 438.97 | 10.91 | 100% |
| 16 | DE | 70.28 | 435.91 | 435.91 | 447.74 | 11.82 | 100% |
| 17 | US | 69.90 | 329.34 | 329.34 | 374.68 | 45.35 | 100% |
| 18 | US | 69.31 | 443.04 | 443.04 | 459.19 | 16.15 | 100% |
| 19 | DE | 68.83 | 497.56 | 497.56 | 505.84 | 8.29 | 100% |
| 20 | FI | 68.76 | 542.11 | 542.11 | 543.71 | 1.6 | 100% |
| 21 | US | 68.57 | 256.79 | 256.79 | 359.06 | 102.26 | 100% |
| 22 | DE | 67.99 | 476.04 | 476.04 | 493.42 | 17.38 | 100% |
| 23 | DE | 67.88 | 482.74 | 482.74 | 499.45 | 16.71 | 100% |
| 24 | NL | 67.28 | 417.29 | 417.29 | 454.88 | 37.59 | 100% |
| 25 | US | 67.17 | 116.44 | 116.44 | 490.24 | 373.8 | 100% |
| 26 | DE | 67.08 | 445.53 | 445.53 | 476.56 | 31.04 | 100% |
| 27 | DE | 66.16 | 480.97 | 480.97 | 509.99 | 29.02 | 100% |
| 28 | DE | 65.98 | 596.91 | 596.91 | 604.96 | 8.05 | 100% |
| 29 | DE | 64.89 | 353.3 | 353.3 | 445.64 | 92.34 | 100% |
| 30 | NL | 64.71 | 660.1 | 660.1 | 666.31 | 6.21 | 100% |
| 31 | DE | 64.66 | 474.58 | 474.58 | 517.81 | 43.23 | 100% |
| 32 | DE | 64.61 | 192.78 | 192.78 | 481.95 | 289.17 | 100% |
| 33 | DE | 63.83 | 210.84 | 210.84 | 493.44 | 282.6 | 100% |
| 34 | NL | 63.71 | 365.4 | 365.4 | 468.75 | 103.35 | 100% |
| 35 | DE | 62.49 | 526.52 | 526.52 | 575.13 | 48.61 | 100% |
| 36 | DE | 62.21 | 438.69 | 438.69 | 523.87 | 85.18 | 100% |
| 37 | US | 61.81 | 451.54 | 451.54 | 536.27 | 84.73 | 100% |
| 38 | DE | 61.78 | 462.72 | 462.72 | 542.77 | 80.05 | 100% |
| 39 | DE | 61.77 | 475.04 | 475.04 | 549.79 | 74.75 | 100% |
| 40 | TR | 61.75 | 751.12 | 751.12 | 762.43 | 11.31 | 100% |
| 41 | AU | 61.58 | 784.91 | 784.91 | 793.24 | 8.34 | 100% |
| 42 | DE | 61.57 | 469.27 | 469.27 | 549.22 | 79.94 | 100% |
| 43 | DE | 60.94 | 479.13 | 479.13 | 563.5 | 84.37 | 100% |
| 44 | DE | 60.74 | 449.67 | 449.67 | 551.96 | 102.29 | 100% |
| 45 | DE | 60.68 | 485.39 | 485.39 | 534.64 | 49.24 | 80% |
| 46 | FI | 60.65 | 814.1 | 814.1 | 824.49 | 10.38 | 100% |
| 47 | FI | 60.35 | 258.05 | 258.05 | 592.64 | 334.59 | 100% |
| 48 | DE | 59.83 | 596.99 | 596.99 | 652.89 | 55.9 | 100% |
| 49 | DE | 59.76 | 446.73 | 446.73 | 568.48 | 121.75 | 100% |
| 50 | CH | 59.45 | 737.04 | 737.04 | 746.06 | 9.02 | 80% |
| 51 | DE | 59.11 | 462.95 | 462.95 | 587.12 | 124.17 | 100% |
| 52 | SG | 58.71 | 951.76 | 951.76 | 959.49 | 7.73 | 100% |
| 53 | DE | 58.49 | 492.49 | 492.49 | 610.77 | 118.29 | 100% |
| 54 | DE | 58.06 | 468.03 | 468.03 | 611.26 | 143.22 | 100% |
| 55 | DE | 57.94 | 471.06 | 471.06 | 614.65 | 143.6 | 100% |
| 56 | DE | 57.43 | 450.51 | 450.51 | 623.25 | 172.74 | 100% |
| 57 | DE | 57.28 | 605.12 | 605.12 | 690.88 | 85.76 | 100% |
| 58 | NL | 56.95 | 485.33 | 485.33 | 642.13 | 156.79 | 100% |
| 59 | DE | 56.62 | 525.0 | 525.0 | 662.14 | 137.14 | 100% |
| 60 | DE | 56.53 | 807.35 | 807.35 | 849.13 | 41.79 | 100% |
| 61 | DE | 56.44 | 432.2 | 432.2 | 653.64 | 221.44 | 100% |
| 62 | DE | 56.30 | 523.38 | 523.38 | 669.07 | 145.69 | 100% |
| 63 | DE | 55.27 | 456.21 | 456.21 | 692.3 | 236.09 | 100% |
| 64 | DE | 54.66 | 481.67 | 481.67 | 711.94 | 230.27 | 100% |
| 65 | DE | 53.88 | 522.71 | 522.71 | 738.82 | 216.11 | 100% |
| 66 | NL | 53.75 | 809.29 | 809.29 | 881.9 | 72.61 | 100% |
| 67 | DE | 53.26 | 364.03 | 364.03 | 883.53 | 519.5 | 100% |
| 68 | FR | 52.27 | 363.67 | 363.67 | 972.08 | 608.41 | 100% |
| 69 | DE | 52.15 | 385.37 | 385.37 | 939.02 | 553.65 | 100% |
| 70 | GB | 51.80 | 711.41 | 711.41 | 855.16 | 143.76 | 100% |
| 71 | SG | 50.48 | 840.18 | 840.18 | 957.97 | 117.79 | 100% |
| 72 | US | 49.32 | 935.33 | 935.33 | 1044.89 | 109.56 | 100% |
| 73 | DE | 46.63 | 1316.51 | 1316.51 | 1355.95 | 39.44 | 80% |
| 74 | FR | 46.58 | 1169.44 | 1169.44 | 1270.54 | 101.1 | 100% |
| 75 | NL | 45.83 | 559.88 | 559.88 | 1292.22 | 732.34 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 175 | 97 | 39 | 12 | 3 | 3.1% | OK |
| miladtahanian/sub.txt | 178 | 132 | 26 | 10 | 4 | 3.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 116 | 46 | 8 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 34 | 6 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 143 | 64 | 10 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 62 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 103 | 27 | 12 | 0 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1423 | 131 | 66 | 3 | 1 | 0.8% | OK |
| 0xRadikal/configs.txt | 954 | 110 | 77 | 13 | 5 | 4.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5629 | 453 | 13 | 3 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 84 | 2 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 215 | 137 | 4 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2363 | 317 | 36 | 7 | 3 | 0.9% | OK |
| Farid-Karimi/mixed_iran.txt | 450 | 75 | 22 | 5 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 73 | 21 | 6 | 3 | 4.1% | OK |
| barry-far/Sub4.txt | 342 | 111 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1308 | 429 | 34 | 5 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 698 | 225 | 68 | 34 | 4 | 1.8% | OK |
| mheidari98/vless | 8184 | 4111 | 283 | 100 | 51 | 1.2% | OK |
| mehrtat/vless.txt | 51 | 7 | 7 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt