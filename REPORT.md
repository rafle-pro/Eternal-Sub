# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47463896345
- **Date UTC:** 2026-12-05 02:00
- **Duration:** 9.74 min
- **Runtime Budget:** 9.74 / 90.0 min (10.8%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=421, ws_non_443=701
- TCP precheck: dropped=546 (reachable endpoints: 3044/3416 in 15.45s)
- Tested: 4721
- Alive: 825
- Allowed country: 650
- Iran alive: 0
- Gemini pass: 178
- Quality fail: 63 (dl=5, jitter=21, ka=37)
- Sustained fail: 2 (drop=2)
- Low score reject: 8
- Egress IP dedup: 14
- GreyNoise reject: 0
- Timeouts: 1180 (ping=1165, xray_port=0, gemini=15, in-flight=0)
- Xray config errors: 77 | Ping conn errors: 2570
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 91 (Gemini: 91, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 589.47 ms
- Median P95: 762.63 ms
- Median jitter: 81.36 ms
- Mean probe success rate: 91.5%
- Mean Gemini quality score: 62.88

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2570 |
| PING_TIMEOUT | 1165 |
| GEMINI_BLOCKED | 451 |
| OTHER_COUNTRY | 175 |
| PASS_GEMINI | 113 |
| HIGH_JITTER | 84 |
| XRAY_CONFIG_ERROR | 77 |
| GEMINI_QFAIL | 63 |
| GEMINI_TIMEOUT | 15 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 69 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 7 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 35 |
| vless | reality | tcp | 443 | 22 |
| vless | reality | tcp | other | 14 |
| vless | reality | grpc | 443 | 5 |
| vmess | tls | tcp | other | 3 |
| vless | tls | xhttp | 443 | 3 |
| vless | reality | grpc | other | 3 |
| vless | tls | tcp | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | tls | tcp | 443 | 1 |
| trojan | tls | ws | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 85.86 | 141.36 | 141.36 | 148.9 | 7.53 | 100% |
| 2 | US | 84.89 | 160.68 | 160.68 | 166.36 | 5.69 | 100% |
| 3 | US | 80.42 | 156.3 | 156.3 | 191.62 | 35.32 | 100% |
| 4 | US | 78.67 | 277.53 | 277.53 | 280.44 | 2.91 | 100% |
| 5 | US | 75.41 | 246.69 | 246.69 | 279.19 | 32.49 | 100% |
| 6 | US | 75.37 | 257.85 | 257.85 | 286.32 | 28.47 | 100% |
| 7 | US | 75.15 | 288.25 | 288.25 | 307.82 | 19.58 | 100% |
| 8 | GB | 73.51 | 389.52 | 389.52 | 393.35 | 3.83 | 100% |
| 9 | NL | 72.10 | 404.44 | 404.44 | 412.61 | 8.16 | 100% |
| 10 | NL | 72.07 | 414.46 | 414.46 | 420.75 | 6.29 | 100% |
| 11 | FR | 72.02 | 427.68 | 427.68 | 431.74 | 4.06 | 100% |
| 12 | DE | 71.70 | 413.68 | 413.68 | 422.13 | 8.45 | 100% |
| 13 | US | 71.58 | 221.39 | 221.39 | 306.78 | 85.39 | 100% |
| 14 | NL | 71.26 | 452.35 | 452.35 | 455.8 | 3.45 | 100% |
| 15 | FR | 71.04 | 448.57 | 448.57 | 453.82 | 5.25 | 100% |
| 16 | DE | 71.04 | 463.4 | 463.4 | 466.06 | 2.66 | 100% |
| 17 | US | 70.74 | 229.33 | 229.33 | 320.42 | 91.09 | 100% |
| 18 | DE | 70.58 | 472.24 | 472.24 | 475.7 | 3.47 | 100% |
| 19 | DE | 70.52 | 416.24 | 416.24 | 430.88 | 14.65 | 100% |
| 20 | DE | 70.33 | 483.11 | 483.11 | 486.0 | 2.89 | 100% |
| 21 | NL | 69.93 | 463.01 | 463.01 | 471.53 | 8.52 | 100% |
| 22 | FI | 69.56 | 457.61 | 457.61 | 469.22 | 11.6 | 100% |
| 23 | GB | 69.13 | 451.62 | 451.62 | 467.07 | 15.44 | 100% |
| 24 | DE | 68.40 | 509.45 | 509.45 | 518.08 | 8.63 | 100% |
| 25 | DE | 68.33 | 500.57 | 500.57 | 511.14 | 10.57 | 100% |
| 26 | DE | 68.33 | 541.79 | 541.79 | 545.59 | 3.79 | 100% |
| 27 | NL | 68.19 | 479.61 | 479.61 | 495.01 | 15.4 | 100% |
| 28 | FI | 68.19 | 525.88 | 525.88 | 532.92 | 7.03 | 100% |
| 29 | DE | 68.12 | 477.38 | 477.38 | 493.67 | 16.29 | 100% |
| 30 | FI | 67.93 | 488.21 | 488.21 | 503.52 | 15.31 | 100% |
| 31 | DE | 67.84 | 483.8 | 483.8 | 500.54 | 16.74 | 100% |
| 32 | FI | 67.26 | 523.66 | 523.66 | 536.33 | 12.67 | 100% |
| 33 | DE | 67.20 | 476.58 | 476.58 | 499.05 | 22.48 | 100% |
| 34 | DE | 66.97 | 462.27 | 462.27 | 489.83 | 27.56 | 100% |
| 35 | DE | 66.19 | 483.73 | 483.73 | 511.85 | 28.12 | 100% |
| 36 | FR | 65.53 | 435.49 | 435.49 | 482.99 | 47.51 | 100% |
| 37 | DE | 64.81 | 540.46 | 540.46 | 565.9 | 25.44 | 100% |
| 38 | FI | 64.78 | 694.37 | 694.37 | 696.05 | 1.69 | 100% |
| 39 | DE | 64.75 | 486.24 | 486.24 | 525.29 | 39.05 | 100% |
| 40 | DE | 64.58 | 537.05 | 537.05 | 564.93 | 27.89 | 100% |
| 41 | DE | 64.41 | 496.36 | 496.36 | 535.61 | 39.25 | 100% |
| 42 | NL | 64.12 | 678.96 | 678.96 | 685.95 | 6.99 | 100% |
| 43 | DE | 64.09 | 534.43 | 534.43 | 566.68 | 32.25 | 100% |
| 44 | DE | 63.77 | 509.48 | 509.48 | 550.78 | 41.3 | 100% |
| 45 | US | 62.95 | 285.3 | 285.3 | 478.1 | 192.8 | 100% |
| 46 | DE | 62.88 | 220.01 | 220.01 | 521.97 | 301.96 | 100% |
| 47 | FI | 62.77 | 627.13 | 627.13 | 650.33 | 23.2 | 100% |
| 48 | DE | 62.59 | 488.34 | 488.34 | 548.06 | 59.73 | 100% |
| 49 | AU | 62.55 | 731.27 | 731.27 | 740.44 | 9.17 | 100% |
| 50 | DE | 61.89 | 489.67 | 489.67 | 557.16 | 67.49 | 100% |
| 51 | SG | 61.00 | 826.59 | 826.59 | 833.66 | 7.07 | 100% |
| 52 | FR | 60.70 | 752.66 | 752.66 | 770.34 | 17.68 | 100% |
| 53 | DE | 60.28 | 426.56 | 426.56 | 551.46 | 124.9 | 100% |
| 54 | SG | 60.25 | 901.08 | 901.08 | 905.0 | 3.93 | 100% |
| 55 | FI | 59.54 | 842.7 | 842.7 | 856.52 | 13.81 | 100% |
| 56 | FI | 59.21 | 265.89 | 265.89 | 640.39 | 374.5 | 100% |
| 57 | FR | 58.55 | 858.41 | 858.41 | 876.79 | 18.38 | 100% |
| 58 | DE | 58.33 | 285.3 | 285.3 | 662.81 | 377.5 | 100% |
| 59 | SG | 58.29 | 928.31 | 928.31 | 940.67 | 12.35 | 100% |
| 60 | FI | 57.95 | 292.53 | 292.53 | 674.51 | 381.98 | 100% |
| 61 | SG | 57.87 | 896.72 | 896.72 | 915.12 | 18.4 | 100% |
| 62 | TR | 57.50 | 570.8 | 570.8 | 667.06 | 96.26 | 100% |
| 63 | DE | 57.06 | 482.63 | 482.63 | 638.79 | 156.17 | 100% |
| 64 | DE | 56.54 | 486.11 | 486.11 | 653.06 | 166.94 | 100% |
| 65 | DE | 56.41 | 480.57 | 480.57 | 655.52 | 174.95 | 100% |
| 66 | NL | 56.08 | 303.96 | 303.96 | 774.64 | 470.69 | 100% |
| 67 | DE | 55.91 | 517.26 | 517.26 | 676.84 | 159.58 | 100% |
| 68 | DE | 55.81 | 491.31 | 491.31 | 674.25 | 182.94 | 100% |
| 69 | DE | 55.75 | 528.07 | 528.07 | 683.97 | 155.89 | 100% |
| 70 | GB | 55.49 | 633.61 | 633.61 | 737.03 | 103.42 | 100% |
| 71 | DE | 55.46 | 474.84 | 474.84 | 684.11 | 209.27 | 100% |
| 72 | DE | 55.07 | 529.67 | 529.67 | 702.5 | 172.83 | 100% |
| 73 | SG | 54.67 | 1123.6 | 1123.6 | 1140.91 | 17.31 | 100% |
| 74 | US | 54.50 | 659.36 | 659.36 | 769.64 | 110.28 | 100% |
| 75 | NL | 54.38 | 976.22 | 976.22 | 1011.4 | 35.18 | 100% |
| 76 | DE | 54.08 | 516.62 | 516.62 | 731.51 | 214.89 | 100% |
| 77 | DE | 53.86 | 582.02 | 582.02 | 749.67 | 167.65 | 100% |
| 78 | SG | 53.42 | 1356.56 | 1356.56 | 1365.19 | 8.63 | 100% |
| 79 | DE | 53.05 | 571.8 | 571.8 | 693.93 | 122.13 | 80% |
| 80 | DE | 52.49 | 542.98 | 542.98 | 791.05 | 248.07 | 100% |
| 81 | DE | 52.40 | 600.99 | 600.99 | 721.06 | 120.07 | 80% |
| 82 | US | 52.21 | 790.69 | 790.69 | 892.79 | 102.11 | 100% |
| 83 | DE | 52.10 | 981.0 | 981.0 | 1038.3 | 57.3 | 100% |
| 84 | FR | 51.92 | 1148.0 | 1148.0 | 1161.72 | 13.72 | 80% |
| 85 | NL | 51.89 | 470.41 | 470.41 | 850.9 | 380.49 | 100% |
| 86 | BE | 51.73 | 795.5 | 795.5 | 904.65 | 109.15 | 100% |
| 87 | DE | 51.18 | 375.35 | 375.35 | 1056.18 | 680.83 | 100% |
| 88 | FR | 50.79 | 392.75 | 392.75 | 1056.84 | 664.09 | 100% |
| 89 | FR | 50.50 | 396.15 | 396.15 | 1081.34 | 685.18 | 100% |
| 90 | DE | 49.58 | 1289.76 | 1289.76 | 1332.4 | 42.64 | 100% |
| 91 | SG | 46.36 | 1318.49 | 1318.49 | 1396.14 | 77.65 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 137 | 52 | 41 | 6 | 4 | 7.7% | OK |
| miladtahanian/sub.txt | 184 | 134 | 22 | 8 | 2 | 1.5% | OK |
| R3ZARAHIMI/Original-Configs.txt | 118 | 40 | 16 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 57 | 7 | 3 | 1 | 1 | 14.3% | OK |
| MahanKenway/vless.txt | 130 | 54 | 8 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 111 | 51 | 34 | 21 | 10 | 19.6% | OK |
| Au1rxx/v2ray-base64.txt | 1454 | 109 | 50 | 4 | 3 | 2.8% | OK |
| 0xRadikal/configs.txt | 1016 | 162 | 110 | 18 | 11 | 6.8% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5681 | 451 | 15 | 6 | 3 | 0.7% | OK |
| F0rc3Run/proxies.txt | 86 | 1 | 1 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 209 | 100 | 9 | 1 | 1 | 1.0% | OK |
| ninjastrikers/all.txt | 2338 | 382 | 33 | 4 | 3 | 0.8% | OK |
| Farid-Karimi/mixed_iran.txt | 538 | 84 | 22 | 3 | 2 | 2.4% | OK |
| liketolivefree/sub.txt | 222 | 70 | 10 | 5 | 2 | 2.9% | OK |
| barry-far/Sub4.txt | 174 | 43 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1270 | 432 | 84 | 7 | 2 | 0.5% | OK |
| radarhub.top/vless.txt | 739 | 233 | 61 | 12 | 3 | 1.3% | OK |
| mheidari98/vless | 7958 | 3921 | 305 | 80 | 44 | 1.1% | OK |
| mehrtat/vless.txt | 64 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt