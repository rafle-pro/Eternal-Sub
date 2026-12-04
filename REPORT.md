# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47346508442
- **Date UTC:** 2026-12-04 13:52
- **Duration:** 9.18 min
- **Runtime Budget:** 9.18 / 90.0 min (10.2%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=430, ws_non_443=873
- TCP precheck: dropped=679 (reachable endpoints: 2920/3381 in 16.39s)
- Tested: 4777
- Alive: 356
- Allowed country: 266
- Iran alive: 0
- Gemini pass: 89
- Quality fail: 25 (dl=1, jitter=9, ka=15)
- Sustained fail: 2 (drop=2)
- Low score reject: 9
- Egress IP dedup: 9
- GreyNoise reject: 0
- Timeouts: 1493 (ping=1481, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 82 | Ping conn errors: 2807
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 44 (Gemini: 44, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 698.56 ms
- Median P95: 950.74 ms
- Median jitter: 86.52 ms
- Mean probe success rate: 81.4%
- Mean Gemini quality score: 66.19

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2807 |
| PING_TIMEOUT | 1481 |
| GEMINI_BLOCKED | 161 |
| OTHER_COUNTRY | 90 |
| XRAY_CONFIG_ERROR | 82 |
| PASS_GEMINI | 62 |
| HIGH_JITTER | 51 |
| GEMINI_QFAIL | 25 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_NET_ERR_35 | 4 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |
| common/errors: The feature gRPC transport (with unnecessary costs, etc.) is deprecated, not recommended for using and might be removed. Plea | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 15 |
| vless | reality | tcp | other | 13 |
| vless | tls | xhttp | 443 | 4 |
| vless | tls | ws | 443 | 3 |
| vless | reality | grpc | other | 3 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| vless | tls | xhttp | other | 1 |
| vless | reality | xhttp | other | 1 |
| vless | reality | grpc | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 92.13 | 67.98 | 67.98 | 73.19 | 5.21 | 100% |
| 2 | US | 83.36 | 184.0 | 184.0 | 189.75 | 5.76 | 100% |
| 3 | CA | 82.38 | 208.17 | 208.17 | 211.47 | 3.3 | 100% |
| 4 | US | 81.81 | 121.86 | 121.86 | 165.44 | 43.58 | 100% |
| 5 | US | 81.79 | 192.53 | 192.53 | 203.74 | 11.21 | 100% |
| 6 | US | 79.01 | 275.5 | 275.5 | 277.25 | 1.75 | 100% |
| 7 | US | 78.81 | 275.48 | 275.48 | 278.2 | 2.72 | 100% |
| 8 | US | 75.63 | 251.29 | 251.29 | 280.37 | 29.08 | 100% |
| 9 | NL | 74.63 | 367.91 | 367.91 | 370.5 | 2.59 | 100% |
| 10 | US | 73.88 | 312.39 | 312.39 | 332.81 | 20.42 | 100% |
| 11 | US | 73.86 | 271.59 | 271.59 | 306.22 | 34.63 | 100% |
| 12 | GB | 73.07 | 385.18 | 385.18 | 392.16 | 6.98 | 100% |
| 13 | FI | 72.29 | 422.03 | 422.03 | 425.77 | 3.74 | 100% |
| 14 | NL | 71.78 | 378.69 | 378.69 | 394.47 | 15.78 | 100% |
| 15 | NL | 71.17 | 445.02 | 445.02 | 450.22 | 5.2 | 100% |
| 16 | US | 70.63 | 312.87 | 312.87 | 358.27 | 45.4 | 100% |
| 17 | DE | 69.76 | 452.04 | 452.04 | 463.61 | 11.57 | 100% |
| 18 | DE | 68.65 | 348.47 | 348.47 | 397.95 | 49.49 | 100% |
| 19 | NL | 67.82 | 461.19 | 461.19 | 482.94 | 21.75 | 100% |
| 20 | GB | 67.62 | 420.02 | 420.02 | 453.97 | 33.95 | 100% |
| 21 | DE | 67.54 | 469.65 | 469.65 | 491.37 | 21.72 | 100% |
| 22 | US | 66.87 | 88.76 | 88.76 | 578.74 | 489.98 | 100% |
| 23 | GB | 66.29 | 417.18 | 417.18 | 463.59 | 46.41 | 100% |
| 24 | FI | 66.19 | 547.31 | 547.31 | 562.16 | 14.86 | 100% |
| 25 | NL | 64.73 | 474.67 | 474.67 | 517.22 | 42.55 | 100% |
| 26 | DE | 63.96 | 526.82 | 526.82 | 561.99 | 35.16 | 100% |
| 27 | FR | 63.81 | 365.79 | 365.79 | 467.2 | 101.41 | 100% |
| 28 | DE | 63.77 | 474.63 | 474.63 | 526.51 | 51.88 | 100% |
| 29 | DE | 62.80 | 558.38 | 558.38 | 595.59 | 37.21 | 100% |
| 30 | DE | 62.05 | 706.56 | 706.56 | 721.96 | 15.39 | 100% |
| 31 | DE | 60.45 | 248.13 | 248.13 | 599.8 | 351.67 | 100% |
| 32 | FI | 59.41 | 276.41 | 276.41 | 617.31 | 340.9 | 100% |
| 33 | DE | 58.89 | 862.42 | 862.42 | 878.11 | 15.68 | 100% |
| 34 | SG | 58.79 | 941.11 | 941.11 | 949.32 | 8.21 | 100% |
| 35 | SG | 58.39 | 944.61 | 944.61 | 954.82 | 10.21 | 100% |
| 36 | GB | 58.38 | 533.79 | 533.79 | 591.75 | 57.96 | 80% |
| 37 | AU | 57.26 | 790.61 | 790.61 | 828.73 | 38.12 | 100% |
| 38 | SG | 56.35 | 967.34 | 967.34 | 988.29 | 20.95 | 100% |
| 39 | FR | 50.97 | 389.25 | 389.25 | 1046.23 | 656.98 | 100% |
| 40 | SG | 49.75 | 798.26 | 798.26 | 950.74 | 152.48 | 100% |
| 41 | SG | 48.08 | 1566.48 | 1566.48 | 1599.27 | 32.79 | 100% |
| 42 | SG | 46.60 | 1241.73 | 1241.73 | 1328.25 | 86.52 | 100% |
| 43 | US | 45.73 | 1058.0 | 1058.0 | 1209.73 | 151.72 | 100% |
| 44 | NL | 45.04 | 861.83 | 861.83 | 1152.88 | 291.05 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 164 | 76 | 30 | 5 | 4 | 5.3% | OK |
| miladtahanian/sub.txt | 171 | 122 | 10 | 8 | 1 | 0.8% | OK |
| R3ZARAHIMI/Original-Configs.txt | 140 | 53 | 10 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 32 | 8 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 137 | 63 | 2 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 66 | 21 | 5 | 2 | 1 | 4.8% | OK |
| Au1rxx/v2ray-base64.txt | 1468 | 118 | 49 | 9 | 5 | 4.2% | OK |
| 0xRadikal/configs.txt | 725 | 106 | 58 | 19 | 12 | 11.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5619 | 480 | 10 | 1 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 81 | 2 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 187 | 105 | 1 | 1 | 1 | 1.0% | OK |
| ninjastrikers/all.txt | 2308 | 367 | 11 | 2 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 530 | 86 | 11 | 2 | 1 | 1.2% | OK |
| liketolivefree/sub.txt | 222 | 72 | 5 | 1 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 162 | 31 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1308 | 450 | 23 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 669 | 235 | 22 | 10 | 3 | 1.3% | OK |
| mheidari98/vless | 8458 | 4299 | 104 | 27 | 16 | 0.4% | OK |
| mehrtat/vless.txt | 46 | 2 | 1 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt