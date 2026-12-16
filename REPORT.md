# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/49858446042
- **Date UTC:** 2026-12-16 17:33
- **Duration:** 9.93 min
- **Runtime Budget:** 9.93 / 90.0 min (11.0%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=378, ws_non_443=1013
- TCP precheck: dropped=658 (reachable endpoints: 3178/3637 in 12.99s)
- Tested: 4828
- Alive: 331
- Allowed country: 240
- Iran alive: 0
- Gemini pass: 58
- Quality fail: 14 (dl=4, jitter=7, ka=1, up=2)
- Sustained fail: 3 (drop=3)
- Low score reject: 6
- Egress IP dedup: 2
- GreyNoise reject: 1
- Timeouts: 1649 (ping=1642, xray_port=0, gemini=7, in-flight=0)
- Xray config errors: 79 | Ping conn errors: 2699
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 32 (Gemini: 32, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 948.82 ms
- Median P95: 1316.69 ms
- Median jitter: 151.11 ms
- Mean probe success rate: 81.1%
- Mean Gemini quality score: 65.48

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2699 |
| PING_TIMEOUT | 1642 |
| GEMINI_BLOCKED | 170 |
| OTHER_COUNTRY | 91 |
| XRAY_CONFIG_ERROR | 79 |
| HIGH_JITTER | 77 |
| PASS_GEMINI | 41 |
| GEMINI_QFAIL | 14 |
| GEMINI_TIMEOUT | 7 |
| GEMINI_NET_ERR_35 | 5 |
| GEMINI_SUSTAIN_FAIL | 3 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 72 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 6 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 16 |
| vless | reality | tcp | other | 6 |
| vless | reality | xhttp | other | 3 |
| vless | tls | ws | 443 | 2 |
| vmess | tls | tcp | other | 2 |
| trojan | tls | tcp | 443 | 1 |
| vless | tls | xhttp | 443 | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 92.12 | 55.13 | 55.13 | 66.21 | 11.08 | 100% |
| 2 | US | 90.14 | 94.53 | 94.53 | 98.47 | 3.94 | 100% |
| 3 | US | 85.63 | 151.17 | 151.17 | 156.41 | 5.24 | 100% |
| 4 | US | 80.53 | 215.15 | 215.15 | 225.82 | 10.68 | 100% |
| 5 | US | 80.14 | 78.63 | 78.63 | 176.74 | 98.11 | 100% |
| 6 | US | 76.78 | 109.83 | 109.83 | 222.21 | 112.39 | 100% |
| 7 | US | 70.79 | 323.63 | 323.63 | 363.31 | 39.67 | 100% |
| 8 | GB | 68.06 | 530.35 | 530.35 | 537.35 | 7.0 | 100% |
| 9 | GB | 68.00 | 566.27 | 566.27 | 568.2 | 1.93 | 100% |
| 10 | GB | 67.79 | 566.63 | 566.63 | 569.52 | 2.89 | 100% |
| 11 | NL | 67.07 | 560.83 | 560.83 | 568.37 | 7.54 | 100% |
| 12 | FR | 66.43 | 602.06 | 602.06 | 606.96 | 4.9 | 100% |
| 13 | DE | 66.04 | 606.56 | 606.56 | 612.88 | 6.31 | 100% |
| 14 | FR | 65.44 | 569.69 | 569.69 | 585.26 | 15.57 | 100% |
| 15 | DE | 65.36 | 630.7 | 630.7 | 637.31 | 6.61 | 100% |
| 16 | NL | 63.99 | 588.25 | 588.25 | 610.03 | 21.78 | 100% |
| 17 | SG | 63.49 | 716.52 | 716.52 | 722.29 | 5.77 | 100% |
| 18 | FR | 63.47 | 616.87 | 616.87 | 637.02 | 20.16 | 100% |
| 19 | DE | 63.10 | 633.29 | 633.29 | 653.12 | 19.83 | 100% |
| 20 | US | 62.85 | 385.5 | 385.5 | 490.37 | 104.86 | 100% |
| 21 | DE | 62.53 | 661.52 | 661.52 | 680.58 | 19.06 | 100% |
| 22 | DE | 62.31 | 646.13 | 646.13 | 669.24 | 23.11 | 100% |
| 23 | NL | 62.01 | 727.85 | 727.85 | 740.6 | 12.75 | 100% |
| 24 | TR | 61.14 | 722.89 | 722.89 | 741.85 | 18.95 | 100% |
| 25 | SG | 59.11 | 881.48 | 881.48 | 893.67 | 12.18 | 100% |
| 26 | SG | 56.51 | 807.41 | 807.41 | 849.34 | 41.93 | 100% |
| 27 | FI | 56.01 | 661.63 | 661.63 | 745.83 | 84.2 | 100% |
| 28 | FR | 54.72 | 556.49 | 556.49 | 718.96 | 162.47 | 100% |
| 29 | DE | 51.02 | 687.88 | 687.88 | 866.28 | 178.4 | 100% |
| 30 | DE | 50.49 | 623.7 | 623.7 | 872.46 | 248.76 | 100% |
| 31 | FI | 46.71 | 1118.39 | 1118.39 | 1229.01 | 110.62 | 100% |
| 32 | DE | 45.68 | 822.42 | 822.42 | 1113.93 | 291.51 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 133 | 29 | 15 | 3 | 1 | 3.4% | OK |
| miladtahanian/sub.txt | 190 | 87 | 14 | 1 | 1 | 1.1% | OK |
| R3ZARAHIMI/Original-Configs.txt | 134 | 49 | 15 | 5 | 2 | 4.1% | OK |
| roosterkid/V2RAY_RAW.txt | 38 | 5 | 1 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 135 | 63 | 2 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 64 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 179 | 20 | 16 | 5 | 3 | 15.0% | OK |
| Au1rxx/v2ray-base64.txt | 1654 | 119 | 50 | 8 | 7 | 5.9% | OK |
| 0xRadikal/configs.txt | 774 | 73 | 37 | 5 | 1 | 1.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6456 | 541 | 10 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 175 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 212 | 57 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2224 | 295 | 12 | 1 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 584 | 109 | 17 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 270 | 91 | 9 | 1 | 1 | 1.1% | OK |
| barry-far/Sub4.txt | 31 | 8 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1545 | 558 | 1 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 563 | 214 | 22 | 2 | 1 | 0.5% | OK |
| mheidari98/vless | 8750 | 4495 | 110 | 23 | 14 | 0.3% | OK |
| mehrtat/vless.txt | 47 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt