# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50170464942
- **Date UTC:** 2026-12-17 22:22
- **Duration:** 8.23 min
- **Runtime Budget:** 8.23 / 90.0 min (9.1%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=415, ws_non_443=910
- TCP precheck: dropped=381 (reachable endpoints: 3087/3411 in 11.22s)
- Tested: 4670
- Alive: 416
- Allowed country: 324
- Iran alive: 0
- Gemini pass: 53
- Quality fail: 7 (dl=3, jitter=3, ka=1)
- Sustained fail: 1 (drop=1)
- Low score reject: 0
- Egress IP dedup: 2
- GreyNoise reject: 1
- Timeouts: 1325 (ping=1317, xray_port=0, gemini=8, in-flight=0)
- Xray config errors: 84 | Ping conn errors: 2807
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 42 (Gemini: 42, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 607.49 ms
- Median P95: 800.35 ms
- Median jitter: 54.01 ms
- Mean probe success rate: 84.6%
- Mean Gemini quality score: 68.96

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2807 |
| PING_TIMEOUT | 1317 |
| GEMINI_BLOCKED | 253 |
| OTHER_COUNTRY | 92 |
| XRAY_CONFIG_ERROR | 84 |
| HIGH_JITTER | 46 |
| PASS_GEMINI | 45 |
| GEMINI_NET_ERR_35 | 10 |
| GEMINI_TIMEOUT | 8 |
| GEMINI_QFAIL | 7 |
| GEMINI_SUSTAIN_FAIL | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 78 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 3 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 20 |
| vmess | tls | tcp | other | 11 |
| vless | reality | tcp | other | 7 |
| vless | reality | xhttp | other | 3 |
| trojan | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 90.77 | 86.35 | 86.35 | 90.49 | 4.14 | 100% |
| 2 | US | 84.85 | 124.54 | 124.54 | 144.65 | 20.12 | 100% |
| 3 | US | 78.59 | 254.64 | 254.64 | 263.97 | 9.33 | 100% |
| 4 | US | 77.37 | 274.0 | 274.0 | 284.56 | 10.56 | 100% |
| 5 | GB | 75.20 | 350.55 | 350.55 | 353.88 | 3.33 | 100% |
| 6 | FR | 74.72 | 375.23 | 375.23 | 375.94 | 0.71 | 100% |
| 7 | DE | 73.89 | 382.84 | 382.84 | 386.06 | 3.22 | 100% |
| 8 | DE | 73.84 | 388.16 | 388.16 | 390.58 | 2.43 | 100% |
| 9 | NL | 73.63 | 369.1 | 369.1 | 376.51 | 7.41 | 100% |
| 10 | DE | 73.55 | 386.31 | 386.31 | 390.56 | 4.24 | 100% |
| 11 | DE | 73.54 | 380.7 | 380.7 | 386.14 | 5.44 | 100% |
| 12 | DE | 73.34 | 388.78 | 388.78 | 393.58 | 4.8 | 100% |
| 13 | GB | 73.12 | 399.53 | 399.53 | 403.34 | 3.81 | 100% |
| 14 | US | 72.80 | 329.96 | 329.96 | 352.32 | 22.36 | 100% |
| 15 | FR | 72.68 | 385.12 | 385.12 | 394.16 | 9.05 | 100% |
| 16 | DE | 72.50 | 379.74 | 379.74 | 391.02 | 11.29 | 100% |
| 17 | DE | 72.36 | 432.9 | 432.9 | 434.34 | 1.45 | 100% |
| 18 | US | 71.93 | 301.53 | 301.53 | 340.06 | 38.53 | 100% |
| 19 | NL | 71.72 | 386.96 | 386.96 | 401.13 | 14.18 | 100% |
| 20 | DE | 71.63 | 388.82 | 388.82 | 403.1 | 14.28 | 100% |
| 21 | US | 71.57 | 340.75 | 340.75 | 368.4 | 27.65 | 100% |
| 22 | NL | 71.56 | 350.0 | 350.0 | 374.93 | 24.93 | 100% |
| 23 | NL | 71.24 | 438.45 | 438.45 | 444.53 | 6.08 | 100% |
| 24 | NL | 70.80 | 366.97 | 366.97 | 392.28 | 25.31 | 100% |
| 25 | FR | 70.79 | 403.19 | 403.19 | 419.21 | 16.02 | 100% |
| 26 | NL | 70.78 | 364.96 | 364.96 | 391.01 | 26.05 | 100% |
| 27 | NL | 70.49 | 455.84 | 455.84 | 462.67 | 6.82 | 100% |
| 28 | TR | 69.33 | 516.9 | 516.9 | 519.43 | 2.53 | 100% |
| 29 | DE | 69.20 | 428.21 | 428.21 | 448.48 | 20.27 | 100% |
| 30 | US | 67.02 | 277.56 | 277.56 | 388.75 | 111.19 | 100% |
| 31 | NL | 63.64 | 375.79 | 375.79 | 473.73 | 97.94 | 100% |
| 32 | NL | 62.44 | 367.88 | 367.88 | 492.23 | 124.35 | 100% |
| 33 | FI | 60.91 | 640.1 | 640.1 | 675.17 | 35.07 | 100% |
| 34 | NL | 60.59 | 862.48 | 862.48 | 868.17 | 5.69 | 100% |
| 35 | AU | 60.43 | 812.91 | 812.91 | 824.76 | 11.84 | 100% |
| 36 | US | 60.20 | 430.02 | 430.02 | 554.13 | 124.1 | 100% |
| 37 | FI | 59.65 | 462.75 | 462.75 | 576.75 | 114.0 | 100% |
| 38 | SG | 58.88 | 953.07 | 953.07 | 959.71 | 6.64 | 100% |
| 39 | US | 53.39 | 289.48 | 289.48 | 1059.75 | 770.27 | 100% |
| 40 | NL | 51.49 | 1119.32 | 1119.32 | 1162.66 | 43.34 | 100% |
| 41 | DE | 51.30 | 402.53 | 402.53 | 984.84 | 582.31 | 100% |
| 42 | NL | 48.40 | 527.22 | 527.22 | 1058.73 | 531.52 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 844 | 212 | 114 | 20 | 16 | 7.5% | OK |
| miladtahanian/sub.txt | 176 | 93 | 10 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 131 | 41 | 9 | 3 | 2 | 4.9% | OK |
| roosterkid/V2RAY_RAW.txt | 48 | 4 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 127 | 62 | 4 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 165 | 15 | 11 | 4 | 4 | 26.7% | OK |
| Au1rxx/v2ray-base64.txt | 1581 | 28 | 10 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 1304 | 97 | 46 | 4 | 4 | 4.1% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6737 | 444 | 12 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 248 | 2 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 211 | 41 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2279 | 235 | 14 | 3 | 3 | 1.3% | OK |
| Farid-Karimi/mixed_iran.txt | 643 | 98 | 19 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 270 | 98 | 4 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1572 | 566 | 7 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 785 | 260 | 14 | 5 | 1 | 0.4% | OK |
| mheidari98/vless | 8034 | 4017 | 142 | 12 | 11 | 0.3% | OK |
| mehrtat/vless.txt | 67 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt