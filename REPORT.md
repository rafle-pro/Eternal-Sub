# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50233372746
- **Date UTC:** 2026-12-18 05:44
- **Duration:** 9.45 min
- **Runtime Budget:** 9.45 / 90.0 min (10.5%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=413, ws_non_443=1126
- TCP precheck: dropped=356 (reachable endpoints: 3138/3445 in 11.47s)
- Tested: 4841
- Alive: 566
- Allowed country: 479
- Iran alive: 0
- Gemini pass: 183
- Quality fail: 86 (dl=6, jitter=18, ka=59, up=3)
- Sustained fail: 7 (drop=7)
- Low score reject: 2
- Egress IP dedup: 15
- GreyNoise reject: 0
- Timeouts: 1297 (ping=1286, xray_port=0, gemini=11, in-flight=0)
- Xray config errors: 81 | Ping conn errors: 2863
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 73 (Gemini: 73, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 553.57 ms
- Median P95: 684.56 ms
- Median jitter: 34.97 ms
- Mean probe success rate: 86.0%
- Mean Gemini quality score: 67.87

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2863 |
| PING_TIMEOUT | 1286 |
| GEMINI_BLOCKED | 274 |
| PASS_GEMINI | 90 |
| OTHER_COUNTRY | 87 |
| GEMINI_QFAIL | 86 |
| XRAY_CONFIG_ERROR | 81 |
| HIGH_JITTER | 45 |
| GEMINI_NET_ERR_35 | 11 |
| GEMINI_TIMEOUT | 11 |
| GEMINI_SUSTAIN_FAIL | 7 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 26 |
| vless | reality | tcp | 443 | 13 |
| vless | reality | tcp | other | 12 |
| vmess | tls | tcp | other | 9 |
| trojan | tls | ws | 443 | 5 |
| vless | reality | xhttp | other | 3 |
| vless | reality | xhttp | 443 | 2 |
| trojan | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| trojan | tls | tcp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 90.11 | 97.67 | 97.67 | 100.57 | 2.9 | 100% |
| 2 | US | 84.36 | 159.76 | 159.76 | 168.49 | 8.72 | 100% |
| 3 | US | 78.75 | 270.79 | 270.79 | 274.98 | 4.19 | 100% |
| 4 | US | 77.21 | 264.49 | 264.49 | 278.73 | 14.24 | 100% |
| 5 | US | 75.08 | 328.9 | 328.9 | 337.76 | 8.86 | 100% |
| 6 | NL | 75.02 | 340.61 | 340.61 | 347.06 | 6.45 | 100% |
| 7 | US | 74.57 | 332.01 | 332.01 | 342.93 | 10.91 | 100% |
| 8 | NL | 74.49 | 359.47 | 359.47 | 364.48 | 5.0 | 100% |
| 9 | NL | 74.00 | 363.08 | 363.08 | 369.88 | 6.8 | 100% |
| 10 | DE | 73.87 | 381.25 | 381.25 | 384.91 | 3.65 | 100% |
| 11 | DE | 73.52 | 379.6 | 379.6 | 385.38 | 5.78 | 100% |
| 12 | NL | 73.40 | 352.59 | 352.59 | 365.1 | 12.51 | 100% |
| 13 | DE | 73.31 | 390.41 | 390.41 | 395.06 | 4.65 | 100% |
| 14 | DE | 73.21 | 385.29 | 385.29 | 391.47 | 6.19 | 100% |
| 15 | DE | 73.16 | 368.23 | 368.23 | 378.4 | 10.16 | 100% |
| 16 | NL | 72.47 | 345.41 | 345.41 | 365.5 | 20.09 | 100% |
| 17 | DE | 72.33 | 389.29 | 389.29 | 399.41 | 10.12 | 100% |
| 18 | FR | 72.31 | 376.11 | 376.11 | 389.34 | 13.23 | 100% |
| 19 | DE | 72.31 | 429.82 | 429.82 | 432.01 | 2.19 | 100% |
| 20 | DE | 72.30 | 386.12 | 386.12 | 397.09 | 10.97 | 100% |
| 21 | GB | 72.16 | 391.26 | 391.26 | 401.91 | 10.65 | 100% |
| 22 | FR | 72.14 | 379.22 | 379.22 | 392.69 | 13.47 | 100% |
| 23 | DE | 72.01 | 420.93 | 420.93 | 426.28 | 5.34 | 100% |
| 24 | FR | 71.68 | 375.94 | 375.94 | 393.01 | 17.07 | 100% |
| 25 | FI | 71.64 | 431.51 | 431.51 | 436.77 | 5.26 | 100% |
| 26 | NL | 71.36 | 359.6 | 359.6 | 383.15 | 23.55 | 100% |
| 27 | FR | 71.20 | 383.43 | 383.43 | 401.64 | 18.21 | 100% |
| 28 | DE | 70.68 | 421.05 | 421.05 | 433.71 | 12.66 | 100% |
| 29 | NL | 70.03 | 436.25 | 436.25 | 449.51 | 13.26 | 100% |
| 30 | DE | 70.01 | 431.32 | 431.32 | 445.74 | 14.42 | 100% |
| 31 | DE | 69.96 | 435.1 | 435.1 | 448.98 | 13.88 | 100% |
| 32 | FR | 69.92 | 371.58 | 371.58 | 402.03 | 30.45 | 100% |
| 33 | DE | 69.90 | 397.37 | 397.37 | 420.62 | 23.26 | 100% |
| 34 | NL | 69.83 | 433.69 | 433.69 | 448.71 | 15.02 | 100% |
| 35 | DE | 69.79 | 436.75 | 436.75 | 451.33 | 14.58 | 100% |
| 36 | DE | 69.09 | 444.84 | 444.84 | 461.98 | 17.14 | 100% |
| 37 | TR | 68.95 | 511.33 | 511.33 | 516.68 | 5.35 | 100% |
| 38 | DE | 68.77 | 424.67 | 424.67 | 448.69 | 24.03 | 100% |
| 39 | DE | 68.45 | 490.5 | 490.5 | 502.24 | 11.74 | 100% |
| 40 | DE | 68.43 | 418.12 | 418.12 | 446.3 | 28.19 | 100% |
| 41 | DE | 68.30 | 438.26 | 438.26 | 462.19 | 23.93 | 100% |
| 42 | DE | 68.16 | 435.45 | 435.45 | 461.08 | 25.62 | 100% |
| 43 | DE | 68.04 | 428.56 | 428.56 | 456.83 | 28.27 | 100% |
| 44 | NL | 67.83 | 367.56 | 367.56 | 417.34 | 49.79 | 100% |
| 45 | DE | 67.74 | 447.23 | 447.23 | 472.91 | 25.68 | 100% |
| 46 | DE | 67.57 | 424.43 | 424.43 | 457.49 | 33.06 | 100% |
| 47 | US | 67.41 | 276.91 | 276.91 | 341.55 | 64.64 | 80% |
| 48 | DE | 67.30 | 428.0 | 428.0 | 462.23 | 34.23 | 100% |
| 49 | DE | 67.12 | 414.35 | 414.35 | 454.17 | 39.82 | 100% |
| 50 | US | 66.43 | 317.61 | 317.61 | 409.31 | 91.7 | 100% |
| 51 | DE | 66.37 | 466.69 | 466.69 | 497.67 | 30.98 | 100% |
| 52 | DE | 66.06 | 441.65 | 441.65 | 482.24 | 40.59 | 100% |
| 53 | US | 65.58 | 448.57 | 448.57 | 491.37 | 42.8 | 100% |
| 54 | DE | 65.49 | 443.31 | 443.31 | 488.6 | 45.29 | 100% |
| 55 | DE | 65.17 | 413.48 | 413.48 | 472.69 | 59.21 | 100% |
| 56 | DE | 64.99 | 432.71 | 432.71 | 486.57 | 53.86 | 100% |
| 57 | DE | 64.62 | 431.85 | 431.85 | 489.94 | 58.09 | 100% |
| 58 | DE | 63.41 | 422.76 | 422.76 | 499.16 | 76.4 | 100% |
| 59 | DE | 63.06 | 418.17 | 418.17 | 501.47 | 83.3 | 100% |
| 60 | GB | 62.79 | 420.9 | 420.9 | 506.67 | 85.77 | 100% |
| 61 | DE | 62.50 | 423.69 | 423.69 | 512.19 | 88.5 | 100% |
| 62 | NL | 61.40 | 390.64 | 390.64 | 518.59 | 127.95 | 100% |
| 63 | AU | 59.62 | 788.72 | 788.72 | 808.7 | 19.97 | 100% |
| 64 | DE | 59.54 | 592.33 | 592.33 | 652.76 | 60.43 | 100% |
| 65 | US | 59.04 | 834.22 | 834.22 | 852.27 | 18.05 | 100% |
| 66 | DE | 58.37 | 610.66 | 610.66 | 679.58 | 68.91 | 100% |
| 67 | GB | 57.83 | 410.91 | 410.91 | 609.94 | 199.03 | 100% |
| 68 | AU | 56.94 | 793.68 | 793.68 | 834.12 | 40.44 | 100% |
| 69 | NL | 54.31 | 588.34 | 588.34 | 740.03 | 151.69 | 100% |
| 70 | SG | 49.52 | 983.96 | 983.96 | 1076.46 | 92.51 | 100% |
| 71 | US | 48.84 | 712.2 | 712.2 | 950.5 | 238.3 | 100% |
| 72 | DE | 45.78 | 555.53 | 555.53 | 996.5 | 440.98 | 80% |
| 73 | US | 45.55 | 669.3 | 669.3 | 1172.91 | 503.61 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 1521 | 670 | 196 | 54 | 26 | 3.9% | OK |
| miladtahanian/sub.txt | 185 | 77 | 13 | 1 | 1 | 1.3% | OK |
| R3ZARAHIMI/Original-Configs.txt | 131 | 31 | 5 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 75 | 1 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 130 | 60 | 4 | 1 | 1 | 1.7% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 290 | 20 | 12 | 4 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1486 | 25 | 11 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 1192 | 115 | 57 | 10 | 8 | 7.0% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6810 | 457 | 11 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 241 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 217 | 52 | 1 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2170 | 246 | 15 | 6 | 3 | 1.2% | OK |
| Farid-Karimi/mixed_iran.txt | 643 | 104 | 17 | 3 | 1 | 1.0% | OK |
| liketolivefree/sub.txt | 270 | 102 | 7 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1572 | 572 | 6 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1498 | 653 | 92 | 71 | 19 | 2.9% | OK |
| mheidari98/vless | 7818 | 3488 | 118 | 32 | 13 | 0.4% | OK |
| mehrtat/vless.txt | 81 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt