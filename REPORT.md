# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47071786248
- **Date UTC:** 2026-12-03 09:10
- **Duration:** 9.5 min
- **Runtime Budget:** 9.5 / 90.0 min (10.6%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=496, ws_non_443=714
- TCP precheck: dropped=818 (reachable endpoints: 2872/3421 in 18.89s)
- Tested: 4793
- Alive: 631
- Allowed country: 476
- Iran alive: 0
- Gemini pass: 98
- Quality fail: 54 (dl=7, jitter=11, ka=35, up=1)
- Sustained fail: 3 (drop=3)
- Low score reject: 3
- Egress IP dedup: 2
- GreyNoise reject: 0
- Timeouts: 1273 (ping=1266, xray_port=0, gemini=7, in-flight=0)
- Xray config errors: 78 | Ping conn errors: 2759
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 36 (Gemini: 36, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 530.85 ms
- Median P95: 704.9 ms
- Median jitter: 68.23 ms
- Mean probe success rate: 87.5%
- Mean Gemini quality score: 65.51

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2759 |
| PING_TIMEOUT | 1266 |
| GEMINI_BLOCKED | 360 |
| OTHER_COUNTRY | 155 |
| XRAY_CONFIG_ERROR | 78 |
| HIGH_JITTER | 59 |
| GEMINI_QFAIL | 54 |
| PASS_GEMINI | 41 |
| GEMINI_NET_ERR_35 | 10 |
| GEMINI_TIMEOUT | 7 |
| GEMINI_SUSTAIN_FAIL | 3 |
| GEMINI_NET_ERR_60 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 73 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 9 |
| vless | tls | ws | 443 | 8 |
| vless | reality | tcp | other | 6 |
| vless | tls | xhttp | 443 | 4 |
| vmess | tls | tcp | other | 3 |
| vless | reality | xhttp | other | 2 |
| vless | reality | grpc | other | 2 |
| vless | tls | grpc | 443 | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 89.36 | 84.96 | 84.96 | 96.87 | 11.91 | 100% |
| 2 | US | 83.98 | 188.07 | 188.07 | 189.56 | 1.49 | 100% |
| 3 | US | 79.55 | 146.36 | 146.36 | 194.5 | 48.14 | 100% |
| 4 | FR | 76.33 | 337.75 | 337.75 | 338.32 | 0.57 | 100% |
| 5 | GB | 74.80 | 336.72 | 336.72 | 345.22 | 8.5 | 100% |
| 6 | DE | 72.98 | 372.19 | 372.19 | 382.47 | 10.28 | 100% |
| 7 | FR | 72.93 | 382.61 | 382.61 | 390.86 | 8.25 | 100% |
| 8 | NL | 72.19 | 413.63 | 413.63 | 419.48 | 5.85 | 100% |
| 9 | DE | 71.22 | 440.85 | 440.85 | 446.58 | 5.73 | 100% |
| 10 | US | 71.21 | 290.49 | 290.49 | 340.11 | 49.63 | 100% |
| 11 | NL | 70.94 | 366.39 | 366.39 | 390.88 | 24.49 | 100% |
| 12 | DE | 70.84 | 441.25 | 441.25 | 448.89 | 7.64 | 100% |
| 13 | US | 68.67 | 300.92 | 300.92 | 372.67 | 71.75 | 100% |
| 14 | NL | 68.58 | 446.85 | 446.85 | 466.85 | 20.0 | 100% |
| 15 | DE | 68.13 | 419.85 | 419.85 | 449.81 | 29.97 | 100% |
| 16 | DE | 68.00 | 436.56 | 436.56 | 463.09 | 26.53 | 100% |
| 17 | DE | 68.00 | 460.72 | 460.72 | 481.42 | 20.7 | 100% |
| 18 | FI | 67.20 | 495.02 | 495.02 | 513.54 | 18.52 | 100% |
| 19 | NL | 66.64 | 179.59 | 179.59 | 422.06 | 242.47 | 100% |
| 20 | DE | 65.83 | 488.27 | 488.27 | 517.98 | 29.71 | 100% |
| 21 | DE | 64.17 | 205.6 | 205.6 | 485.49 | 279.89 | 100% |
| 22 | NL | 64.12 | 477.08 | 477.08 | 500.01 | 22.93 | 80% |
| 23 | FI | 64.08 | 634.65 | 634.65 | 648.02 | 13.38 | 100% |
| 24 | FI | 63.53 | 503.86 | 503.86 | 549.02 | 45.16 | 100% |
| 25 | FR | 62.51 | 359.64 | 359.64 | 488.9 | 129.25 | 100% |
| 26 | SG | 62.05 | 799.77 | 799.77 | 803.99 | 4.22 | 100% |
| 27 | NL | 60.58 | 222.73 | 222.73 | 631.3 | 408.58 | 100% |
| 28 | SG | 57.70 | 963.99 | 963.99 | 976.47 | 12.47 | 100% |
| 29 | FI | 56.17 | 281.26 | 281.26 | 812.88 | 531.62 | 100% |
| 30 | GB | 55.89 | 492.96 | 492.96 | 672.19 | 179.23 | 100% |
| 31 | AU | 55.67 | 945.66 | 945.66 | 974.18 | 28.52 | 100% |
| 32 | SG | 52.75 | 1223.01 | 1223.01 | 1245.21 | 22.2 | 100% |
| 33 | SG | 51.13 | 1430.57 | 1430.57 | 1449.03 | 18.47 | 100% |
| 34 | FR | 48.08 | 1087.64 | 1087.64 | 1180.21 | 92.58 | 100% |
| 35 | SG | 46.33 | 1453.57 | 1453.57 | 1514.16 | 60.59 | 100% |
| 36 | US | 46.07 | 548.87 | 548.87 | 1282.71 | 733.83 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 187 | 82 | 38 | 3 | 2 | 2.4% | OK |
| miladtahanian/sub.txt | 172 | 119 | 13 | 1 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 116 | 42 | 8 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 47 | 8 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 150 | 68 | 9 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 76 | 20 | 4 | 3 | 3 | 15.0% | OK |
| Au1rxx/v2ray-base64.txt | 1342 | 122 | 66 | 4 | 2 | 1.6% | OK |
| 0xRadikal/configs.txt | 818 | 110 | 60 | 7 | 7 | 6.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5718 | 549 | 41 | 6 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 87 | 3 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 278 | 155 | 13 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2351 | 431 | 38 | 0 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 491 | 92 | 15 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 74 | 23 | 3 | 1 | 1.4% | OK |
| barry-far/Sub4.txt | 432 | 127 | 2 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1308 | 399 | 45 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 943 | 396 | 72 | 34 | 5 | 1.3% | OK |
| mheidari98/vless | 8390 | 3961 | 179 | 35 | 15 | 0.4% | OK |
| mehrtat/vless.txt | 51 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt