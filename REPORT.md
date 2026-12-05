# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47558756403
- **Date UTC:** 2026-12-05 19:27
- **Duration:** 9.39 min
- **Runtime Budget:** 9.39 / 90.0 min (10.4%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=404, ws_non_443=834
- TCP precheck: dropped=750 (reachable endpoints: 3024/3548 in 18.64s)
- Tested: 4825
- Alive: 378
- Allowed country: 287
- Iran alive: 0
- Gemini pass: 80
- Quality fail: 31 (dl=6, jitter=7, ka=16, up=2)
- Sustained fail: 1 (drop=1)
- Low score reject: 3
- Egress IP dedup: 5
- GreyNoise reject: 0
- Timeouts: 1344 (ping=1331, xray_port=0, gemini=13, in-flight=0)
- Xray config errors: 79 | Ping conn errors: 2969
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 40 (Gemini: 40, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 745.57 ms
- Median P95: 1085.09 ms
- Median jitter: 131.31 ms
- Mean probe success rate: 83.2%
- Mean Gemini quality score: 66.14

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2969 |
| PING_TIMEOUT | 1331 |
| GEMINI_BLOCKED | 192 |
| OTHER_COUNTRY | 91 |
| XRAY_CONFIG_ERROR | 79 |
| HIGH_JITTER | 68 |
| PASS_GEMINI | 48 |
| GEMINI_QFAIL | 31 |
| GEMINI_TIMEOUT | 13 |
| GEMINI_NET_ERR_35 | 2 |
| GEMINI_SUSTAIN_FAIL | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 73 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 17 |
| vless | reality | tcp | other | 9 |
| vless | tls | ws | 443 | 4 |
| vmess | tls | tcp | other | 3 |
| vless | tls | xhttp | 443 | 3 |
| vless | reality | xhttp | 443 | 3 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 90.53 | 56.92 | 56.92 | 76.03 | 19.11 | 100% |
| 2 | US | 86.98 | 127.97 | 127.97 | 134.73 | 6.76 | 100% |
| 3 | US | 82.18 | 167.14 | 167.14 | 185.42 | 18.28 | 100% |
| 4 | US | 81.00 | 234.67 | 234.67 | 237.28 | 2.61 | 100% |
| 5 | US | 80.44 | 243.63 | 243.63 | 246.56 | 2.92 | 100% |
| 6 | US | 76.65 | 299.24 | 299.24 | 307.02 | 7.78 | 100% |
| 7 | GB | 74.77 | 339.25 | 339.25 | 347.3 | 8.06 | 100% |
| 8 | DE | 74.73 | 369.19 | 369.19 | 371.04 | 1.85 | 100% |
| 9 | US | 74.53 | 291.7 | 291.7 | 314.28 | 22.58 | 100% |
| 10 | NL | 73.65 | 357.81 | 357.81 | 367.67 | 9.85 | 100% |
| 11 | NO | 73.52 | 395.49 | 395.49 | 398.1 | 2.61 | 100% |
| 12 | NO | 72.96 | 393.97 | 393.97 | 399.69 | 5.72 | 100% |
| 13 | US | 72.82 | 422.97 | 422.97 | 423.94 | 0.96 | 100% |
| 14 | FR | 72.60 | 389.83 | 389.83 | 398.35 | 8.52 | 100% |
| 15 | NL | 72.50 | 417.66 | 417.66 | 421.16 | 3.49 | 100% |
| 16 | DE | 70.60 | 469.78 | 469.78 | 473.53 | 3.76 | 100% |
| 17 | NL | 69.71 | 435.17 | 435.17 | 450.58 | 15.41 | 100% |
| 18 | FR | 69.45 | 458.48 | 458.48 | 470.55 | 12.07 | 100% |
| 19 | NL | 68.70 | 476.9 | 476.9 | 489.78 | 12.88 | 100% |
| 20 | DE | 68.56 | 496.46 | 496.46 | 506.44 | 9.98 | 100% |
| 21 | NL | 68.17 | 563.61 | 563.61 | 565.05 | 1.44 | 100% |
| 22 | DE | 68.06 | 456.43 | 456.43 | 477.65 | 21.23 | 100% |
| 23 | DE | 66.90 | 451.5 | 451.5 | 482.33 | 30.83 | 100% |
| 24 | SE | 64.44 | 676.11 | 676.11 | 681.71 | 5.6 | 100% |
| 25 | US | 63.66 | 314.34 | 314.34 | 458.2 | 143.87 | 100% |
| 26 | NL | 58.73 | 472.17 | 472.17 | 548.67 | 76.5 | 80% |
| 27 | DE | 58.01 | 477.58 | 477.58 | 615.22 | 137.65 | 100% |
| 28 | AU | 57.89 | 955.61 | 955.61 | 967.74 | 12.13 | 100% |
| 29 | SG | 57.59 | 962.58 | 962.58 | 975.9 | 13.31 | 100% |
| 30 | NL | 57.12 | 471.14 | 471.14 | 634.74 | 163.6 | 100% |
| 31 | NL | 56.37 | 579.71 | 579.71 | 691.56 | 111.85 | 100% |
| 32 | GB | 54.96 | 550.32 | 550.32 | 710.81 | 160.5 | 100% |
| 33 | SG | 53.87 | 1468.48 | 1468.48 | 1469.03 | 0.55 | 100% |
| 34 | SG | 52.95 | 979.12 | 979.12 | 1027.41 | 48.29 | 100% |
| 35 | DE | 52.51 | 494.89 | 494.89 | 801.55 | 306.67 | 100% |
| 36 | SE | 51.84 | 741.33 | 741.33 | 869.86 | 128.53 | 100% |
| 37 | DE | 51.32 | 747.06 | 747.06 | 884.85 | 137.79 | 100% |
| 38 | DE | 48.91 | 499.52 | 499.52 | 1048.87 | 549.35 | 100% |
| 39 | SE | 47.91 | 778.63 | 778.63 | 1002.45 | 223.83 | 100% |
| 40 | DE | 47.58 | 1183.82 | 1183.82 | 1228.27 | 44.45 | 80% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 143 | 54 | 24 | 6 | 5 | 9.3% | OK |
| miladtahanian/sub.txt | 175 | 125 | 12 | 8 | 1 | 0.8% | OK |
| R3ZARAHIMI/Original-Configs.txt | 114 | 36 | 4 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 30 | 5 | 2 | 1 | 1 | 20.0% | OK |
| MahanKenway/vless.txt | 129 | 61 | 4 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 94 | 43 | 16 | 6 | 2 | 4.7% | OK |
| Au1rxx/v2ray-base64.txt | 1507 | 117 | 44 | 4 | 1 | 0.9% | OK |
| 0xRadikal/configs.txt | 741 | 97 | 59 | 14 | 11 | 11.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5800 | 482 | 13 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 81 | 2 | 1 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 211 | 101 | 2 | 2 | 2 | 2.0% | OK |
| ninjastrikers/all.txt | 2285 | 352 | 26 | 6 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 487 | 75 | 11 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 73 | 1 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 1 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1365 | 473 | 17 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 717 | 223 | 24 | 8 | 3 | 1.3% | OK |
| mheidari98/vless | 8636 | 4431 | 118 | 22 | 14 | 0.3% | OK |
| mehrtat/vless.txt | 44 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt