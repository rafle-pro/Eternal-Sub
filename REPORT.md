# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/49989640304
- **Date UTC:** 2026-12-17 06:21
- **Duration:** 10.94 min
- **Runtime Budget:** 10.94 / 90.0 min (12.2%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=391, ws_non_443=1203
- TCP precheck: dropped=365 (reachable endpoints: 3174/3490 in 11.58s)
- Tested: 4879
- Alive: 676
- Allowed country: 534
- Iran alive: 0
- Gemini pass: 188
- Quality fail: 100 (dl=7, jitter=18, ka=73, up=2)
- Sustained fail: 4 (drop=4)
- Low score reject: 7
- Egress IP dedup: 8
- GreyNoise reject: 1
- Timeouts: 1384 (ping=1375, xray_port=0, gemini=9, in-flight=0)
- Xray config errors: 79 | Ping conn errors: 2667
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 68 (Gemini: 68, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 802.5 ms
- Median P95: 954.87 ms
- Median jitter: 76.5 ms
- Mean probe success rate: 86.3%
- Mean Gemini quality score: 60.87

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2667 |
| PING_TIMEOUT | 1375 |
| GEMINI_BLOCKED | 326 |
| OTHER_COUNTRY | 142 |
| GEMINI_QFAIL | 100 |
| PASS_GEMINI | 84 |
| HIGH_JITTER | 82 |
| XRAY_CONFIG_ERROR | 79 |
| GEMINI_NET_ERR_35 | 10 |
| GEMINI_TIMEOUT | 9 |
| GEMINI_SUSTAIN_FAIL | 4 |
| GEMINI_NET_ERR_56 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 31 |
| vless | tls | ws | 443 | 21 |
| vless | reality | tcp | other | 10 |
| vless | reality | xhttp | other | 3 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| vless | reality | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 93.55 | 56.44 | 56.44 | 59.81 | 3.36 | 100% |
| 2 | US | 89.81 | 96.67 | 96.67 | 101.39 | 4.72 | 100% |
| 3 | US | 88.33 | 113.02 | 113.02 | 118.65 | 5.62 | 100% |
| 4 | US | 83.07 | 66.77 | 66.77 | 140.44 | 73.67 | 100% |
| 5 | US | 79.44 | 122.11 | 122.11 | 188.09 | 65.98 | 100% |
| 6 | US | 76.42 | 325.87 | 325.87 | 328.53 | 2.66 | 100% |
| 7 | US | 75.76 | 281.43 | 281.43 | 299.26 | 17.82 | 100% |
| 8 | NL | 68.19 | 557.45 | 557.45 | 559.68 | 2.22 | 100% |
| 9 | NL | 68.17 | 557.81 | 557.81 | 560.06 | 2.25 | 100% |
| 10 | FR | 67.64 | 548.43 | 548.43 | 554.78 | 6.35 | 100% |
| 11 | US | 67.50 | 221.64 | 221.64 | 377.96 | 156.32 | 100% |
| 12 | FR | 66.83 | 592.04 | 592.04 | 596.27 | 4.23 | 100% |
| 13 | FR | 66.81 | 599.3 | 599.3 | 602.62 | 3.33 | 100% |
| 14 | DE | 66.71 | 598.34 | 598.34 | 602.29 | 3.95 | 100% |
| 15 | DE | 66.58 | 598.27 | 598.27 | 602.92 | 4.65 | 100% |
| 16 | FR | 66.14 | 603.0 | 603.0 | 609.27 | 6.28 | 100% |
| 17 | AU | 65.83 | 627.52 | 627.52 | 632.11 | 4.59 | 100% |
| 18 | FR | 65.52 | 555.38 | 555.38 | 572.97 | 17.6 | 100% |
| 19 | GB | 65.44 | 566.16 | 566.16 | 582.32 | 16.16 | 100% |
| 20 | NL | 65.36 | 587.34 | 587.34 | 600.4 | 13.06 | 100% |
| 21 | NL | 65.18 | 586.69 | 586.69 | 600.95 | 14.26 | 100% |
| 22 | SE | 65.12 | 673.04 | 673.04 | 675.52 | 2.48 | 100% |
| 23 | TR | 64.73 | 689.78 | 689.78 | 692.25 | 2.47 | 100% |
| 24 | FI | 63.31 | 694.05 | 694.05 | 703.59 | 9.54 | 100% |
| 25 | DE | 62.59 | 740.32 | 740.32 | 748.13 | 7.82 | 100% |
| 26 | DE | 62.12 | 750.81 | 750.81 | 760.04 | 9.23 | 100% |
| 27 | DE | 62.03 | 736.8 | 736.8 | 748.26 | 11.46 | 100% |
| 28 | DE | 62.02 | 617.18 | 617.18 | 647.88 | 30.7 | 100% |
| 29 | DE | 61.96 | 593.17 | 593.17 | 629.49 | 36.31 | 100% |
| 30 | GB | 61.91 | 653.55 | 653.55 | 678.2 | 24.64 | 100% |
| 31 | FI | 61.87 | 654.69 | 654.69 | 679.46 | 24.77 | 100% |
| 32 | SE | 61.15 | 842.47 | 842.47 | 847.11 | 4.64 | 100% |
| 33 | DE | 60.49 | 734.82 | 734.82 | 756.43 | 21.6 | 100% |
| 34 | NL | 60.09 | 839.74 | 839.74 | 850.54 | 10.81 | 100% |
| 35 | DE | 59.11 | 741.13 | 741.13 | 772.07 | 30.94 | 100% |
| 36 | NL | 59.02 | 829.44 | 829.44 | 848.21 | 18.77 | 100% |
| 37 | NL | 58.82 | 594.45 | 594.45 | 662.85 | 68.4 | 100% |
| 38 | NL | 58.70 | 575.29 | 575.29 | 651.84 | 76.54 | 100% |
| 39 | DE | 58.52 | 744.34 | 744.34 | 779.59 | 35.25 | 100% |
| 40 | DE | 58.25 | 711.75 | 711.75 | 731.59 | 19.83 | 80% |
| 41 | DE | 58.21 | 742.88 | 742.88 | 781.12 | 38.24 | 100% |
| 42 | DE | 58.02 | 744.73 | 744.73 | 784.29 | 39.57 | 100% |
| 43 | CH | 57.38 | 951.39 | 951.39 | 967.11 | 15.72 | 100% |
| 44 | FI | 56.45 | 716.23 | 716.23 | 778.42 | 62.19 | 100% |
| 45 | NL | 56.35 | 873.83 | 873.83 | 906.53 | 32.7 | 100% |
| 46 | DE | 55.49 | 672.76 | 672.76 | 761.02 | 88.26 | 100% |
| 47 | NL | 55.46 | 669.17 | 669.17 | 759.18 | 90.01 | 100% |
| 48 | DE | 55.39 | 730.97 | 730.97 | 802.51 | 71.53 | 100% |
| 49 | NL | 55.13 | 683.26 | 683.26 | 773.48 | 90.22 | 100% |
| 50 | DE | 54.31 | 628.75 | 628.75 | 757.35 | 128.6 | 100% |
| 51 | DE | 54.31 | 727.88 | 727.88 | 815.8 | 87.92 | 100% |
| 52 | US | 53.90 | 552.7 | 552.7 | 741.49 | 188.79 | 100% |
| 53 | NL | 53.60 | 838.76 | 838.76 | 906.32 | 67.56 | 100% |
| 54 | FR | 53.57 | 1354.58 | 1354.58 | 1362.49 | 7.91 | 100% |
| 55 | DE | 52.70 | 739.1 | 739.1 | 850.95 | 111.85 | 100% |
| 56 | NL | 52.69 | 636.45 | 636.45 | 800.0 | 163.55 | 100% |
| 57 | NL | 52.62 | 628.93 | 628.93 | 799.27 | 170.34 | 100% |
| 58 | NL | 50.97 | 898.04 | 898.04 | 988.76 | 90.72 | 100% |
| 59 | NL | 50.40 | 860.79 | 860.79 | 973.09 | 112.3 | 100% |
| 60 | FI | 50.25 | 990.06 | 990.06 | 1069.76 | 79.7 | 100% |
| 61 | TR | 48.54 | 1162.18 | 1162.18 | 1233.49 | 71.31 | 100% |
| 62 | DE | 47.04 | 735.1 | 735.1 | 1037.64 | 302.54 | 100% |
| 63 | DE | 46.56 | 717.06 | 717.06 | 1069.17 | 352.12 | 100% |
| 64 | NL | 46.33 | 856.91 | 856.91 | 1089.64 | 232.74 | 100% |
| 65 | US | 46.28 | 603.16 | 603.16 | 1170.52 | 567.36 | 100% |
| 66 | FR | 46.04 | 1368.16 | 1368.16 | 1443.31 | 75.15 | 100% |
| 67 | DE | 45.63 | 757.36 | 757.36 | 1120.79 | 363.43 | 100% |
| 68 | DE | 45.50 | 755.36 | 755.36 | 1130.33 | 374.97 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 151 | 33 | 15 | 1 | 0 | 0.0% | OK |
| miladtahanian/sub.txt | 167 | 77 | 11 | 1 | 1 | 1.3% | OK |
| R3ZARAHIMI/Original-Configs.txt | 127 | 37 | 8 | 1 | 1 | 2.7% | OK |
| roosterkid/V2RAY_RAW.txt | 45 | 4 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 132 | 65 | 7 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 221 | 34 | 12 | 1 | 1 | 2.9% | OK |
| Au1rxx/v2ray-base64.txt | 1556 | 61 | 25 | 6 | 5 | 8.2% | OK |
| 0xRadikal/configs.txt | 740 | 96 | 69 | 8 | 6 | 6.2% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6567 | 511 | 21 | 5 | 3 | 0.6% | OK |
| F0rc3Run/proxies.txt | 176 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 233 | 54 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2283 | 311 | 27 | 4 | 3 | 1.0% | OK |
| Farid-Karimi/mixed_iran.txt | 648 | 102 | 24 | 2 | 1 | 1.0% | OK |
| liketolivefree/sub.txt | 270 | 97 | 9 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 114 | 45 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1371 | 437 | 10 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1470 | 788 | 138 | 69 | 19 | 2.4% | OK |
| mheidari98/vless | 8510 | 4023 | 300 | 88 | 28 | 0.7% | OK |
| mehrtat/vless.txt | 73 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt