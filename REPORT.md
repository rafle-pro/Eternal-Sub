# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47194875842
- **Date UTC:** 2026-12-03 20:30
- **Duration:** 9.65 min
- **Runtime Budget:** 9.65 / 90.0 min (10.7%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=453, ws_non_443=691
- TCP precheck: dropped=737 (reachable endpoints: 2895/3426 in 13.28s)
- Tested: 4692
- Alive: 505
- Allowed country: 368
- Iran alive: 0
- Gemini pass: 77
- Quality fail: 10 (dl=3, jitter=5, ka=1, up=1)
- Sustained fail: 5 (drop=5)
- Low score reject: 7
- Egress IP dedup: 9
- GreyNoise reject: 1
- Timeouts: 1383 (ping=1373, xray_port=0, gemini=10, in-flight=0)
- Xray config errors: 82 | Ping conn errors: 2652
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 45 (Gemini: 45, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 730.79 ms
- Median P95: 995.13 ms
- Median jitter: 145.2 ms
- Mean probe success rate: 88.2%
- Mean Gemini quality score: 60.04

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2652 |
| PING_TIMEOUT | 1373 |
| GEMINI_BLOCKED | 275 |
| OTHER_COUNTRY | 137 |
| XRAY_CONFIG_ERROR | 82 |
| HIGH_JITTER | 80 |
| PASS_GEMINI | 62 |
| GEMINI_QFAIL | 10 |
| GEMINI_TIMEOUT | 10 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_SUSTAIN_FAIL | 5 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 77 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 19 |
| vless | tls | xhttp | 443 | 6 |
| vless | reality | tcp | other | 5 |
| vless | reality | grpc | 443 | 4 |
| vless | reality | grpc | other | 3 |
| vless | reality | xhttp | other | 2 |
| vless | tls | ws | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | tls | httpupgrade | other | 1 |
| vless | reality | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 88.23 | 121.66 | 121.66 | 124.62 | 2.96 | 100% |
| 2 | US | 75.20 | 324.66 | 324.66 | 333.89 | 9.23 | 100% |
| 3 | US | 72.99 | 103.25 | 103.25 | 302.3 | 199.05 | 100% |
| 4 | US | 72.50 | 324.89 | 324.89 | 350.85 | 25.96 | 100% |
| 5 | US | 68.91 | 345.37 | 345.37 | 393.6 | 48.23 | 100% |
| 6 | DE | 67.76 | 488.79 | 488.79 | 505.04 | 16.25 | 100% |
| 7 | US | 67.72 | 141.99 | 141.99 | 424.19 | 282.2 | 100% |
| 8 | DE | 66.86 | 609.61 | 609.61 | 611.32 | 1.71 | 100% |
| 9 | GB | 66.68 | 541.59 | 541.59 | 554.48 | 12.89 | 100% |
| 10 | DE | 66.57 | 609.45 | 609.45 | 612.64 | 3.19 | 100% |
| 11 | NL | 66.41 | 593.7 | 593.7 | 599.9 | 6.2 | 100% |
| 12 | AU | 66.24 | 598.4 | 598.4 | 604.83 | 6.43 | 100% |
| 13 | DE | 65.67 | 644.77 | 644.77 | 647.95 | 3.19 | 100% |
| 14 | NL | 64.98 | 643.99 | 643.99 | 650.88 | 6.89 | 100% |
| 15 | NL | 64.95 | 589.87 | 589.87 | 605.06 | 15.19 | 100% |
| 16 | FI | 64.60 | 694.57 | 694.57 | 697.15 | 2.58 | 100% |
| 17 | SE | 63.42 | 656.49 | 656.49 | 670.6 | 14.11 | 100% |
| 18 | SG | 63.28 | 761.34 | 761.34 | 763.22 | 1.88 | 100% |
| 19 | FI | 62.27 | 690.85 | 690.85 | 707.12 | 16.27 | 100% |
| 20 | DE | 62.04 | 610.5 | 610.5 | 642.38 | 31.88 | 100% |
| 21 | DE | 61.48 | 812.6 | 812.6 | 818.48 | 5.88 | 100% |
| 22 | US | 60.59 | 246.03 | 246.03 | 595.52 | 349.49 | 100% |
| 23 | DE | 60.41 | 729.04 | 729.04 | 752.07 | 23.04 | 100% |
| 24 | US | 59.92 | 543.58 | 543.58 | 615.56 | 71.98 | 100% |
| 25 | DE | 59.52 | 667.81 | 667.81 | 709.27 | 41.46 | 100% |
| 26 | DE | 59.37 | 908.57 | 908.57 | 916.58 | 8.0 | 100% |
| 27 | DE | 58.94 | 622.8 | 622.8 | 681.2 | 58.39 | 100% |
| 28 | DE | 56.68 | 291.2 | 291.2 | 755.35 | 464.15 | 100% |
| 29 | DE | 55.70 | 327.99 | 327.99 | 762.09 | 434.09 | 100% |
| 30 | NL | 54.70 | 328.68 | 328.68 | 832.51 | 503.84 | 100% |
| 31 | FR | 54.30 | 585.44 | 585.44 | 739.28 | 153.84 | 100% |
| 32 | NL | 54.14 | 551.79 | 551.79 | 733.89 | 182.1 | 100% |
| 33 | FI | 54.08 | 679.92 | 679.92 | 789.41 | 109.49 | 100% |
| 34 | FI | 53.73 | 362.54 | 362.54 | 848.67 | 486.13 | 100% |
| 35 | SG | 53.29 | 806.77 | 806.77 | 886.46 | 79.69 | 100% |
| 36 | FI | 52.91 | 703.0 | 703.0 | 825.69 | 122.69 | 100% |
| 37 | NL | 51.11 | 1022.44 | 1022.44 | 1084.33 | 61.88 | 100% |
| 38 | SE | 50.33 | 766.81 | 766.81 | 919.61 | 152.8 | 100% |
| 39 | DE | 49.98 | 641.35 | 641.35 | 894.88 | 253.53 | 100% |
| 40 | DE | 49.24 | 461.22 | 461.22 | 1078.72 | 617.51 | 100% |
| 41 | NL | 48.89 | 472.67 | 472.67 | 1094.75 | 622.09 | 100% |
| 42 | FR | 47.41 | 481.82 | 481.82 | 1252.73 | 770.91 | 100% |
| 43 | NL | 46.93 | 664.97 | 664.97 | 1062.25 | 397.28 | 100% |
| 44 | DE | 45.43 | 571.42 | 571.42 | 1324.47 | 753.04 | 100% |
| 45 | FI | 45.43 | 990.84 | 990.84 | 1101.39 | 110.55 | 80% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 175 | 97 | 31 | 1 | 1 | 1.0% | OK |
| miladtahanian/sub.txt | 172 | 120 | 14 | 5 | 2 | 1.7% | OK |
| R3ZARAHIMI/Original-Configs.txt | 116 | 43 | 7 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 27 | 6 | 1 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 143 | 64 | 5 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 62 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 56 | 16 | 5 | 3 | 3 | 18.8% | OK |
| Au1rxx/v2ray-base64.txt | 1427 | 142 | 80 | 3 | 1 | 0.7% | OK |
| 0xRadikal/configs.txt | 785 | 94 | 54 | 9 | 4 | 4.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5634 | 444 | 6 | 2 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 84 | 2 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 231 | 133 | 3 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2363 | 314 | 25 | 2 | 2 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 450 | 83 | 17 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 71 | 13 | 4 | 3 | 4.2% | OK |
| barry-far/Sub4.txt | 342 | 111 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1308 | 430 | 35 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 698 | 230 | 15 | 1 | 0 | 0.0% | OK |
| mheidari98/vless | 8184 | 4104 | 191 | 45 | 28 | 0.7% | OK |
| mehrtat/vless.txt | 51 | 7 | 1 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt