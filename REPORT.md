# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/48569511692
- **Date UTC:** 2026-12-10 14:45
- **Duration:** 10.72 min
- **Runtime Budget:** 10.72 / 90.0 min (11.9%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=390, ws_non_443=1270
- TCP precheck: dropped=799 (reachable endpoints: 3396/3819 in 12.46s)
- Tested: 5448
- Alive: 436
- Allowed country: 295
- Iran alive: 0
- Gemini pass: 74
- Quality fail: 14 (dl=5, jitter=6, ka=1, up=2)
- Sustained fail: 2 (drop=2)
- Low score reject: 4
- Egress IP dedup: 5
- GreyNoise reject: 1
- Timeouts: 1952 (ping=1934, xray_port=0, gemini=18, in-flight=0)
- Xray config errors: 85 | Ping conn errors: 2926
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 48 (Gemini: 48, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 812.81 ms
- Median P95: 1004.47 ms
- Median jitter: 131.25 ms
- Mean probe success rate: 82.4%
- Mean Gemini quality score: 66.11

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2926 |
| PING_TIMEOUT | 1934 |
| GEMINI_BLOCKED | 199 |
| OTHER_COUNTRY | 141 |
| XRAY_CONFIG_ERROR | 85 |
| HIGH_JITTER | 67 |
| PASS_GEMINI | 58 |
| GEMINI_TIMEOUT | 18 |
| GEMINI_QFAIL | 14 |
| GEMINI_NET_ERR_35 | 4 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 82 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 25 |
| vless | reality | tcp | other | 9 |
| vmess | tls | tcp | other | 3 |
| vless | tls | ws | 443 | 3 |
| vless | reality | xhttp | other | 3 |
| vless | tls | xhttp | other | 2 |
| vless | reality | grpc | other | 1 |
| vless | tls | xhttp | 443 | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.83 | 146.38 | 146.38 | 163.19 | 16.81 | 100% |
| 2 | US | 83.20 | 192.06 | 192.06 | 196.12 | 4.06 | 100% |
| 3 | US | 80.49 | 155.07 | 155.07 | 190.49 | 35.42 | 100% |
| 4 | US | 78.96 | 247.82 | 247.82 | 257.11 | 9.29 | 100% |
| 5 | US | 78.61 | 239.42 | 239.42 | 253.24 | 13.81 | 100% |
| 6 | US | 78.52 | 196.36 | 196.36 | 226.88 | 30.53 | 100% |
| 7 | US | 77.80 | 240.54 | 240.54 | 258.86 | 18.32 | 100% |
| 8 | US | 75.92 | 164.33 | 164.33 | 237.66 | 73.34 | 100% |
| 9 | US | 75.31 | 79.11 | 79.11 | 265.01 | 185.9 | 100% |
| 10 | US | 71.45 | 227.76 | 227.76 | 310.32 | 82.57 | 100% |
| 11 | US | 70.07 | 139.98 | 139.98 | 350.63 | 210.64 | 100% |
| 12 | NL | 68.83 | 513.96 | 513.96 | 519.53 | 5.57 | 100% |
| 13 | FI | 67.74 | 577.53 | 577.53 | 579.15 | 1.62 | 100% |
| 14 | DE | 67.41 | 514.39 | 514.39 | 527.81 | 13.42 | 100% |
| 15 | DE | 67.31 | 532.39 | 532.39 | 543.18 | 10.79 | 100% |
| 16 | DE | 67.30 | 566.72 | 566.72 | 572.1 | 5.38 | 100% |
| 17 | DE | 67.27 | 499.67 | 499.67 | 516.8 | 17.13 | 100% |
| 18 | NL | 67.12 | 471.78 | 471.78 | 495.98 | 24.2 | 100% |
| 19 | DE | 66.99 | 539.57 | 539.57 | 550.99 | 11.42 | 100% |
| 20 | FI | 66.97 | 588.04 | 588.04 | 592.1 | 4.06 | 100% |
| 21 | FI | 66.71 | 574.43 | 574.43 | 581.85 | 7.42 | 100% |
| 22 | FI | 66.69 | 547.68 | 547.68 | 559.46 | 11.79 | 100% |
| 23 | FI | 66.53 | 539.49 | 539.49 | 553.67 | 14.18 | 100% |
| 24 | FI | 66.14 | 523.48 | 523.48 | 543.17 | 19.69 | 100% |
| 25 | FI | 66.13 | 569.65 | 569.65 | 581.06 | 11.41 | 100% |
| 26 | DE | 65.74 | 562.96 | 562.96 | 577.85 | 14.89 | 100% |
| 27 | US | 65.15 | 162.18 | 162.18 | 500.44 | 338.27 | 100% |
| 28 | NL | 64.85 | 555.63 | 555.63 | 577.7 | 22.07 | 100% |
| 29 | NL | 64.80 | 490.97 | 490.97 | 528.34 | 37.37 | 100% |
| 30 | GB | 64.78 | 474.61 | 474.61 | 516.75 | 42.14 | 100% |
| 31 | FI | 64.74 | 568.92 | 568.92 | 589.14 | 20.23 | 100% |
| 32 | FR | 64.49 | 464.31 | 464.31 | 512.34 | 48.03 | 100% |
| 33 | DE | 64.32 | 553.74 | 553.74 | 579.98 | 26.24 | 100% |
| 34 | DE | 64.20 | 521.94 | 521.94 | 535.22 | 13.28 | 80% |
| 35 | US | 62.23 | 391.7 | 391.7 | 503.16 | 111.46 | 100% |
| 36 | NL | 62.13 | 542.74 | 542.74 | 565.42 | 22.69 | 80% |
| 37 | SG | 59.77 | 830.71 | 830.71 | 844.48 | 13.77 | 100% |
| 38 | SG | 58.29 | 860.03 | 860.03 | 879.94 | 19.91 | 100% |
| 39 | SG | 58.06 | 831.77 | 831.77 | 856.99 | 25.22 | 100% |
| 40 | NL | 57.82 | 275.29 | 275.29 | 707.69 | 432.4 | 100% |
| 41 | US | 57.82 | 560.88 | 560.88 | 656.22 | 95.35 | 100% |
| 42 | SG | 57.12 | 858.6 | 858.6 | 887.27 | 28.67 | 100% |
| 43 | FR | 56.98 | 480.34 | 480.34 | 640.28 | 159.93 | 100% |
| 44 | US | 55.63 | 759.26 | 759.26 | 820.42 | 61.16 | 100% |
| 45 | SE | 55.61 | 570.62 | 570.62 | 702.61 | 131.99 | 100% |
| 46 | SG | 55.11 | 823.83 | 823.83 | 876.77 | 52.95 | 100% |
| 47 | DE | 52.18 | 637.13 | 637.13 | 814.67 | 177.53 | 100% |
| 48 | GB | 48.37 | 751.83 | 751.83 | 977.64 | 225.81 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 146 | 63 | 28 | 3 | 3 | 4.8% | OK |
| miladtahanian/sub.txt | 780 | 740 | 10 | 3 | 2 | 0.3% | OK |
| R3ZARAHIMI/Original-Configs.txt | 144 | 49 | 16 | 4 | 3 | 6.1% | OK |
| roosterkid/V2RAY_RAW.txt | 24 | 3 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 142 | 64 | 1 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 63 | 19 | 11 | 5 | 5 | 26.3% | OK |
| Au1rxx/v2ray-base64.txt | 1430 | 120 | 68 | 11 | 7 | 5.8% | OK |
| 0xRadikal/configs.txt | 787 | 106 | 60 | 14 | 8 | 7.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5886 | 500 | 15 | 3 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 97 | 1 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 7 | 7 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2347 | 391 | 33 | 1 | 1 | 0.3% | OK |
| Farid-Karimi/mixed_iran.txt | 860 | 110 | 26 | 1 | 1 | 0.9% | OK |
| liketolivefree/sub.txt | 65 | 52 | 1 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1569 | 555 | 10 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 574 | 238 | 12 | 3 | 0 | 0.0% | OK |
| mheidari98/vless | 9479 | 4826 | 145 | 26 | 17 | 0.4% | OK |
| mehrtat/vless.txt | 35 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt