# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47408822947
- **Date UTC:** 2026-12-04 19:39
- **Duration:** 9.65 min
- **Runtime Budget:** 9.65 / 90.0 min (10.7%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=431, ws_non_443=696
- TCP precheck: dropped=530 (reachable endpoints: 2996/3371 in 16.34s)
- Tested: 4693
- Alive: 418
- Allowed country: 296
- Iran alive: 0
- Gemini pass: 79
- Quality fail: 33 (dl=3, jitter=8, ka=20, up=2)
- Sustained fail: 2 (drop=2)
- Low score reject: 2
- Egress IP dedup: 6
- GreyNoise reject: 0
- Timeouts: 1466 (ping=1454, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 81 | Ping conn errors: 2663
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 36 (Gemini: 36, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 888.27 ms
- Median P95: 1194.51 ms
- Median jitter: 127.48 ms
- Mean probe success rate: 80.0%
- Mean Gemini quality score: 62.76

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2663 |
| PING_TIMEOUT | 1454 |
| GEMINI_BLOCKED | 200 |
| OTHER_COUNTRY | 122 |
| XRAY_CONFIG_ERROR | 81 |
| HIGH_JITTER | 77 |
| PASS_GEMINI | 44 |
| GEMINI_QFAIL | 33 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_NET_ERR_35 | 5 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 74 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 6 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 13 |
| vless | reality | tcp | other | 11 |
| vless | tls | xhttp | 443 | 4 |
| vless | reality | grpc | other | 4 |
| vless | reality | xhttp | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | reality | xhttp | other | 1 |
| vless | tls | ws | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 93.08 | 59.98 | 59.98 | 64.07 | 4.08 | 100% |
| 2 | US | 84.00 | 123.32 | 123.32 | 149.48 | 26.16 | 100% |
| 3 | US | 83.21 | 191.46 | 191.46 | 195.66 | 4.2 | 100% |
| 4 | US | 79.19 | 67.22 | 67.22 | 194.2 | 126.99 | 100% |
| 5 | US | 76.63 | 320.0 | 320.0 | 322.93 | 2.93 | 100% |
| 6 | US | 74.23 | 108.69 | 108.69 | 269.33 | 160.65 | 100% |
| 7 | US | 71.22 | 316.12 | 316.12 | 355.01 | 38.88 | 100% |
| 8 | US | 67.81 | 332.52 | 332.52 | 397.92 | 65.4 | 100% |
| 9 | NL | 67.51 | 546.1 | 546.1 | 553.54 | 7.44 | 100% |
| 10 | AU | 66.63 | 596.44 | 596.44 | 601.08 | 4.65 | 100% |
| 11 | NL | 66.60 | 584.35 | 584.35 | 590.86 | 6.51 | 100% |
| 12 | FI | 66.46 | 627.23 | 627.23 | 628.64 | 1.41 | 100% |
| 13 | DE | 65.68 | 599.77 | 599.77 | 609.08 | 9.3 | 100% |
| 14 | DE | 65.63 | 602.44 | 602.44 | 611.59 | 9.15 | 100% |
| 15 | US | 65.15 | 355.02 | 355.02 | 442.63 | 87.6 | 100% |
| 16 | GB | 64.67 | 610.75 | 610.75 | 624.27 | 13.51 | 100% |
| 17 | FI | 61.07 | 705.27 | 705.27 | 709.32 | 4.05 | 80% |
| 18 | SE | 60.90 | 752.18 | 752.18 | 768.63 | 16.46 | 100% |
| 19 | NL | 60.88 | 829.01 | 829.01 | 836.48 | 7.47 | 100% |
| 20 | SG | 60.64 | 768.51 | 768.51 | 784.44 | 15.94 | 100% |
| 21 | US | 60.64 | 817.09 | 817.09 | 827.18 | 10.09 | 100% |
| 22 | DE | 60.53 | 428.78 | 428.78 | 547.31 | 118.53 | 100% |
| 23 | NL | 56.84 | 620.92 | 620.92 | 707.32 | 86.4 | 100% |
| 24 | DE | 56.26 | 314.09 | 314.09 | 746.13 | 432.04 | 100% |
| 25 | DE | 55.32 | 336.19 | 336.19 | 775.29 | 439.11 | 100% |
| 26 | FR | 55.19 | 939.89 | 939.89 | 973.02 | 33.13 | 100% |
| 27 | FR | 54.94 | 544.96 | 544.96 | 709.72 | 164.75 | 100% |
| 28 | FI | 53.58 | 369.12 | 369.12 | 849.66 | 480.54 | 100% |
| 29 | FR | 53.51 | 1287.25 | 1287.25 | 1299.63 | 12.38 | 100% |
| 30 | DE | 53.32 | 664.61 | 664.61 | 796.58 | 131.97 | 100% |
| 31 | FI | 52.57 | 414.71 | 414.71 | 861.08 | 446.37 | 100% |
| 32 | NL | 52.31 | 550.15 | 550.15 | 798.2 | 248.04 | 100% |
| 33 | DE | 50.56 | 592.94 | 592.94 | 871.03 | 278.09 | 100% |
| 34 | FI | 50.52 | 663.97 | 663.97 | 876.07 | 212.1 | 100% |
| 35 | SG | 45.99 | 983.23 | 983.23 | 1157.5 | 174.26 | 100% |
| 36 | NL | 45.97 | 672.62 | 672.62 | 1133.32 | 460.71 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 110 | 44 | 27 | 6 | 4 | 9.1% | OK |
| miladtahanian/sub.txt | 171 | 122 | 13 | 8 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 125 | 47 | 8 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 20 | 4 | 1 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 130 | 56 | 1 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 62 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 91 | 26 | 6 | 1 | 1 | 3.8% | OK |
| Au1rxx/v2ray-base64.txt | 1455 | 108 | 49 | 3 | 1 | 0.9% | OK |
| 0xRadikal/configs.txt | 704 | 78 | 40 | 10 | 4 | 5.1% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5611 | 536 | 12 | 2 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 81 | 2 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 187 | 105 | 2 | 1 | 1 | 1.0% | OK |
| ninjastrikers/all.txt | 2308 | 368 | 15 | 1 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 538 | 98 | 14 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 69 | 8 | 1 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 186 | 44 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1270 | 419 | 17 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 628 | 184 | 37 | 10 | 3 | 1.6% | OK |
| mheidari98/vless | 7958 | 3978 | 166 | 34 | 22 | 0.6% | OK |
| mehrtat/vless.txt | 50 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt