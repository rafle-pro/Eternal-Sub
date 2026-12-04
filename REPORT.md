# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47292271447
- **Date UTC:** 2026-12-04 07:58
- **Duration:** 9.63 min
- **Runtime Budget:** 9.63 / 90.0 min (10.7%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=424, ws_non_443=724
- TCP precheck: dropped=771 (reachable endpoints: 2908/3465 in 17.73s)
- Tested: 4697
- Alive: 506
- Allowed country: 368
- Iran alive: 0
- Gemini pass: 115
- Quality fail: 48 (dl=1, jitter=8, ka=37, up=2)
- Sustained fail: 0
- Low score reject: 9
- Egress IP dedup: 12
- GreyNoise reject: 1
- Timeouts: 1343 (ping=1334, xray_port=0, gemini=9, in-flight=0)
- Xray config errors: 81 | Ping conn errors: 2713
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 45 (Gemini: 45, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 769.58 ms
- Median P95: 980.02 ms
- Median jitter: 102.65 ms
- Mean probe success rate: 84.2%
- Mean Gemini quality score: 62.92

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2713 |
| PING_TIMEOUT | 1334 |
| GEMINI_BLOCKED | 240 |
| OTHER_COUNTRY | 138 |
| XRAY_CONFIG_ERROR | 81 |
| PASS_GEMINI | 67 |
| HIGH_JITTER | 63 |
| GEMINI_QFAIL | 48 |
| GEMINI_TIMEOUT | 9 |
| GEMINI_NET_ERR_35 | 4 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 75 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | other | 13 |
| vless | tls | ws | 443 | 12 |
| vless | reality | tcp | 443 | 10 |
| vless | reality | grpc | 443 | 3 |
| vless | tls | xhttp | 443 | 2 |
| vless | reality | grpc | other | 2 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| vless | reality | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 85.64 | 162.8 | 162.8 | 164.19 | 1.39 | 100% |
| 2 | US | 80.15 | 251.5 | 251.5 | 253.75 | 2.25 | 100% |
| 3 | US | 79.28 | 213.3 | 213.3 | 231.93 | 18.63 | 100% |
| 4 | US | 78.31 | 246.16 | 246.16 | 259.57 | 13.41 | 100% |
| 5 | US | 78.08 | 214.1 | 214.1 | 240.3 | 26.21 | 100% |
| 6 | US | 75.89 | 254.9 | 254.9 | 280.77 | 25.87 | 100% |
| 7 | US | 75.74 | 161.41 | 161.41 | 239.08 | 77.67 | 100% |
| 8 | US | 75.69 | 210.3 | 210.3 | 257.19 | 46.89 | 100% |
| 9 | NL | 69.66 | 490.53 | 490.53 | 495.64 | 5.11 | 100% |
| 10 | DE | 69.20 | 492.17 | 492.17 | 499.38 | 7.21 | 100% |
| 11 | FR | 67.92 | 513.16 | 513.16 | 523.81 | 10.64 | 100% |
| 12 | US | 67.42 | 209.88 | 209.88 | 382.54 | 172.67 | 100% |
| 13 | NL | 67.30 | 481.67 | 481.67 | 502.37 | 20.7 | 100% |
| 14 | DE | 67.12 | 546.86 | 546.86 | 556.35 | 9.48 | 100% |
| 15 | FI | 66.10 | 603.57 | 603.57 | 610.0 | 6.43 | 100% |
| 16 | DE | 65.89 | 522.05 | 522.05 | 543.75 | 21.7 | 100% |
| 17 | FI | 64.59 | 678.73 | 678.73 | 683.25 | 4.52 | 100% |
| 18 | NL | 64.17 | 586.59 | 586.59 | 607.4 | 20.81 | 100% |
| 19 | CH | 63.94 | 629.25 | 629.25 | 644.32 | 15.06 | 100% |
| 20 | GB | 62.93 | 496.71 | 496.71 | 549.97 | 53.26 | 100% |
| 21 | DE | 62.83 | 649.63 | 649.63 | 668.55 | 18.93 | 100% |
| 22 | SE | 62.51 | 676.72 | 676.72 | 693.53 | 16.81 | 100% |
| 23 | DE | 62.10 | 653.9 | 653.9 | 677.17 | 23.27 | 100% |
| 24 | DE | 62.02 | 640.45 | 640.45 | 666.66 | 26.2 | 100% |
| 25 | AU | 60.78 | 670.03 | 670.03 | 700.24 | 30.21 | 100% |
| 26 | SG | 60.20 | 820.58 | 820.58 | 832.89 | 12.31 | 100% |
| 27 | FR | 59.56 | 458.21 | 458.21 | 576.56 | 118.35 | 100% |
| 28 | GB | 59.54 | 627.18 | 627.18 | 677.99 | 50.81 | 100% |
| 29 | DE | 58.19 | 281.25 | 281.25 | 676.38 | 395.13 | 100% |
| 30 | FI | 58.03 | 787.36 | 787.36 | 819.41 | 32.05 | 100% |
| 31 | DE | 57.25 | 264.49 | 264.49 | 766.48 | 501.98 | 100% |
| 32 | DE | 57.11 | 642.53 | 642.53 | 717.53 | 75.0 | 100% |
| 33 | US | 56.82 | 915.06 | 915.06 | 938.66 | 23.6 | 100% |
| 34 | DE | 56.72 | 717.43 | 717.43 | 776.09 | 58.66 | 100% |
| 35 | FI | 56.34 | 319.58 | 319.58 | 733.19 | 413.61 | 100% |
| 36 | DE | 56.28 | 626.32 | 626.32 | 719.37 | 93.04 | 100% |
| 37 | NL | 55.17 | 601.35 | 601.35 | 725.9 | 124.56 | 100% |
| 38 | FI | 54.51 | 357.82 | 357.82 | 799.74 | 441.92 | 100% |
| 39 | NL | 53.26 | 854.48 | 854.48 | 922.77 | 68.29 | 100% |
| 40 | DE | 51.99 | 677.62 | 677.62 | 834.88 | 157.26 | 100% |
| 41 | DE | 51.20 | 759.8 | 759.8 | 894.4 | 134.6 | 100% |
| 42 | SG | 50.75 | 1355.04 | 1355.04 | 1381.6 | 26.56 | 100% |
| 43 | FR | 48.98 | 438.31 | 438.31 | 1156.38 | 718.08 | 100% |
| 44 | SG | 47.70 | 1225.84 | 1225.84 | 1298.5 | 72.66 | 100% |
| 45 | SG | 46.55 | 906.62 | 906.62 | 1100.46 | 193.84 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 175 | 97 | 26 | 3 | 2 | 2.1% | OK |
| miladtahanian/sub.txt | 178 | 130 | 12 | 5 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 140 | 51 | 9 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 45 | 9 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 143 | 65 | 6 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 62 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 146 | 48 | 13 | 3 | 3 | 6.2% | OK |
| Au1rxx/v2ray-base64.txt | 1283 | 104 | 51 | 4 | 3 | 2.9% | OK |
| 0xRadikal/configs.txt | 804 | 121 | 65 | 13 | 6 | 5.0% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5605 | 463 | 6 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 84 | 2 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 215 | 139 | 5 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2363 | 329 | 30 | 2 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 450 | 80 | 12 | 2 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 71 | 10 | 3 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 162 | 36 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1308 | 443 | 30 | 1 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 1000 | 437 | 75 | 40 | 11 | 2.5% | OK |
| mheidari98/vless | 8184 | 3929 | 151 | 37 | 18 | 0.5% | OK |
| mehrtat/vless.txt | 46 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt