# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/49515377628
- **Date UTC:** 2026-12-15 10:21
- **Duration:** 11.95 min
- **Runtime Budget:** 11.95 / 90.0 min (13.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=389, ws_non_443=1482
- TCP precheck: dropped=965 (reachable endpoints: 3325/3785 in 12.43s)
- Tested: 5698
- Alive: 485
- Allowed country: 359
- Iran alive: 0
- Gemini pass: 118
- Quality fail: 44 (dl=4, jitter=19, ka=18, up=3)
- Sustained fail: 6 (drop=6)
- Low score reject: 12
- Egress IP dedup: 9
- GreyNoise reject: 6
- Timeouts: 1617 (ping=1605, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 92 | Ping conn errors: 3432
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 41 (Gemini: 41, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 876.02 ms
- Median P95: 1212.94 ms
- Median jitter: 81.79 ms
- Mean probe success rate: 82.5%
- Mean Gemini quality score: 65.36

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3432 |
| PING_TIMEOUT | 1605 |
| GEMINI_BLOCKED | 225 |
| OTHER_COUNTRY | 126 |
| XRAY_CONFIG_ERROR | 92 |
| HIGH_JITTER | 84 |
| PASS_GEMINI | 68 |
| GEMINI_QFAIL | 44 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_SUSTAIN_FAIL | 6 |
| GEMINI_NET_ERR_35 | 4 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 84 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 6 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 13 |
| vless | reality | tcp | other | 11 |
| vless | reality | tcp | 443 | 8 |
| vless | reality | xhttp | other | 4 |
| vmess | tls | tcp | other | 1 |
| vless | reality | xhttp | 443 | 1 |
| vless | reality | grpc | 443 | 1 |
| vless | tls | grpc | 443 | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 89.82 | 102.77 | 102.77 | 105.13 | 2.36 | 100% |
| 2 | US | 87.63 | 133.72 | 133.72 | 135.32 | 1.6 | 100% |
| 3 | US | 86.69 | 106.16 | 106.16 | 123.56 | 17.4 | 100% |
| 4 | US | 85.29 | 105.65 | 105.65 | 132.17 | 26.52 | 100% |
| 5 | US | 85.04 | 148.5 | 148.5 | 157.68 | 9.18 | 100% |
| 6 | US | 84.90 | 101.22 | 101.22 | 132.82 | 31.6 | 100% |
| 7 | US | 84.65 | 111.1 | 111.1 | 139.12 | 28.02 | 100% |
| 8 | US | 83.97 | 138.68 | 138.68 | 157.88 | 19.2 | 100% |
| 9 | US | 82.42 | 121.9 | 121.9 | 160.42 | 38.52 | 100% |
| 10 | US | 82.26 | 147.92 | 147.92 | 174.05 | 26.13 | 100% |
| 11 | US | 82.18 | 161.46 | 161.46 | 182.11 | 20.64 | 100% |
| 12 | US | 82.03 | 154.15 | 154.15 | 178.98 | 24.83 | 100% |
| 13 | US | 72.90 | 37.97 | 37.97 | 411.93 | 373.96 | 100% |
| 14 | US | 72.85 | 151.27 | 151.27 | 235.94 | 84.67 | 80% |
| 15 | US | 72.76 | 324.86 | 324.86 | 349.05 | 24.19 | 100% |
| 16 | NL | 65.97 | 624.05 | 624.05 | 628.32 | 4.28 | 100% |
| 17 | NL | 63.97 | 621.6 | 621.6 | 637.68 | 16.09 | 100% |
| 18 | CH | 63.47 | 692.97 | 692.97 | 701.74 | 8.77 | 100% |
| 19 | NL | 62.93 | 632.6 | 632.6 | 653.68 | 21.08 | 100% |
| 20 | FI | 62.76 | 709.0 | 709.0 | 719.75 | 10.76 | 100% |
| 21 | DE | 62.53 | 746.6 | 746.6 | 754.05 | 7.45 | 100% |
| 22 | DE | 61.05 | 672.49 | 672.49 | 700.17 | 27.67 | 100% |
| 23 | DE | 61.00 | 654.08 | 654.08 | 685.59 | 31.51 | 100% |
| 24 | DE | 60.93 | 692.28 | 692.28 | 717.5 | 25.22 | 100% |
| 25 | FR | 60.27 | 605.82 | 605.82 | 654.65 | 48.83 | 100% |
| 26 | GB | 57.93 | 918.58 | 918.58 | 934.2 | 15.62 | 100% |
| 27 | NL | 56.40 | 1088.24 | 1088.24 | 1097.69 | 9.45 | 100% |
| 28 | NL | 55.49 | 328.39 | 328.39 | 775.62 | 447.23 | 100% |
| 29 | FR | 53.74 | 368.94 | 368.94 | 838.25 | 469.31 | 100% |
| 30 | DE | 52.72 | 861.57 | 861.57 | 935.43 | 73.86 | 100% |
| 31 | DE | 52.28 | 733.23 | 733.23 | 855.84 | 122.61 | 100% |
| 32 | GB | 52.25 | 1203.78 | 1203.78 | 1231.46 | 27.68 | 100% |
| 33 | TR | 52.04 | 1045.04 | 1045.04 | 1092.89 | 47.85 | 100% |
| 34 | DE | 51.15 | 851.96 | 851.96 | 953.09 | 101.14 | 100% |
| 35 | SG | 50.51 | 921.09 | 921.09 | 1013.3 | 92.21 | 100% |
| 36 | DE | 48.79 | 953.82 | 953.82 | 1068.26 | 114.45 | 100% |
| 37 | NL | 48.72 | 861.52 | 861.52 | 1011.8 | 150.28 | 100% |
| 38 | FI | 47.88 | 709.43 | 709.43 | 994.36 | 284.93 | 100% |
| 39 | TR | 46.79 | 1112.26 | 1112.26 | 1222.85 | 110.58 | 100% |
| 40 | FR | 46.50 | 671.21 | 671.21 | 1091.25 | 420.04 | 100% |
| 41 | DE | 46.10 | 1362.91 | 1362.91 | 1437.93 | 75.02 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 761 | 517 | 72 | 14 | 6 | 1.2% | OK |
| miladtahanian/sub.txt | 1105 | 1045 | 20 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 132 | 54 | 16 | 4 | 2 | 3.7% | OK |
| roosterkid/V2RAY_RAW.txt | 44 | 14 | 7 | 6 | 4 | 28.6% | OK |
| MahanKenway/vless.txt | 136 | 65 | 7 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 60 | 16 | 7 | 4 | 3 | 18.8% | OK |
| Au1rxx/v2ray-base64.txt | 1432 | 245 | 93 | 22 | 6 | 2.4% | OK |
| 0xRadikal/configs.txt | 538 | 69 | 34 | 5 | 2 | 2.9% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6246 | 589 | 25 | 5 | 2 | 0.3% | OK |
| F0rc3Run/proxies.txt | 79 | 1 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 204 | 97 | 1 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2320 | 377 | 30 | 3 | 1 | 0.3% | OK |
| Farid-Karimi/mixed_iran.txt | 584 | 94 | 14 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 270 | 77 | 10 | 3 | 1 | 1.3% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1599 | 557 | 5 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1724 | 777 | 42 | 23 | 4 | 0.5% | OK |
| mheidari98/vless | 8582 | 3872 | 100 | 27 | 10 | 0.3% | OK |
| mehrtat/vless.txt | 91 | 5 | 2 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt