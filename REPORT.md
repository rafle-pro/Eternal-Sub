# Github-Gemini — Build Report (v2.2)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46904264937
- **Date UTC:** 2026-12-02 15:42
- **Duration:** 67.29 min
- **Runtime Budget:** 67.29 / 90.0 min (74.8%) — WITHIN BUDGET

## Funnel

- Tested: 9424
- Alive: 763
- Allowed country: 541
- Iran alive: 0
- Gemini pass: 96
- Quality fail: 32 (dl=6, jitter=5, ka=17, up=4)
- Low score reject: 86
- Egress IP dedup: 256
- GreyNoise reject: 1
- Timeouts: 1251 (ping=1235, xray_port=0, gemini=16, in-flight=0)
- Xray config errors: 331 | Ping conn errors: 6131
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 48 (Gemini: 48, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 872.21 ms
- Median P95: 1287.11 ms
- Median jitter: 314.06 ms
- Mean probe success rate: 86.8%
- Mean Gemini quality score: 61.62

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 6131 |
| PING_TIMEOUT | 1235 |
| UNSUPPORTED | 774 |
| GEMINI_BLOCKED | 423 |
| XRAY_CONFIG_ERROR | 331 |
| OTHER_COUNTRY | 222 |
| HIGH_JITTER | 190 |
| PASS_GEMINI | 64 |
| GEMINI_QFAIL | 32 |
| GEMINI_TIMEOUT | 16 |
| GEMINI_NET_ERR_35 | 6 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 15 |
| vless | tls | ws | 443 | 8 |
| vless | reality | tcp | other | 7 |
| vless | reality | grpc | other | 3 |
| vmess | tls | tcp | other | 3 |
| vless | tls | xhttp | 443 | 3 |
| vless | tls | ws | other | 2 |
| vless | reality | grpc | 443 | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | tls | tcp | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | reality | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 86.84 | 145.52 | 145.52 | 146.88 | 1.36 | 100% |
| 2 | US | 86.62 | 144.5 | 144.5 | 147.2 | 2.69 | 100% |
| 3 | US | 85.25 | 141.8 | 141.8 | 152.4 | 10.6 | 100% |
| 4 | US | 82.63 | 205.12 | 205.12 | 208.08 | 2.95 | 100% |
| 5 | US | 75.06 | 233.2 | 233.2 | 274.39 | 41.19 | 100% |
| 6 | US | 75.06 | 265.32 | 265.32 | 293.26 | 27.94 | 100% |
| 7 | US | 74.20 | 86.14 | 86.14 | 286.18 | 200.05 | 100% |
| 8 | US | 72.95 | 249.2 | 249.2 | 301.84 | 52.64 | 100% |
| 9 | US | 71.78 | 229.19 | 229.19 | 306.5 | 77.31 | 100% |
| 10 | FR | 69.18 | 502.5 | 502.5 | 508.07 | 5.58 | 100% |
| 11 | NL | 68.49 | 528.0 | 528.0 | 533.12 | 5.11 | 100% |
| 12 | US | 67.61 | 288.39 | 288.39 | 382.13 | 93.74 | 100% |
| 13 | FI | 67.20 | 594.13 | 594.13 | 596.21 | 2.08 | 100% |
| 14 | DE | 66.90 | 557.92 | 557.92 | 566.84 | 8.92 | 100% |
| 15 | NL | 66.45 | 509.01 | 509.01 | 529.6 | 20.58 | 100% |
| 16 | FR | 66.40 | 516.11 | 516.11 | 535.57 | 19.46 | 100% |
| 17 | US | 66.38 | 508.17 | 508.17 | 529.4 | 21.23 | 100% |
| 18 | US | 66.29 | 407.18 | 407.18 | 457.21 | 50.03 | 100% |
| 19 | NL | 65.52 | 510.13 | 510.13 | 537.02 | 26.88 | 100% |
| 20 | NL | 63.55 | 676.87 | 676.87 | 687.32 | 10.45 | 100% |
| 21 | FR | 63.52 | 612.51 | 612.51 | 633.1 | 20.59 | 100% |
| 22 | DE | 63.24 | 676.68 | 676.68 | 688.98 | 12.3 | 100% |
| 23 | SG | 62.56 | 762.24 | 762.24 | 767.73 | 5.48 | 100% |
| 24 | NL | 61.45 | 567.12 | 567.12 | 614.51 | 47.38 | 100% |
| 25 | GB | 61.05 | 622.1 | 622.1 | 659.74 | 37.65 | 100% |
| 26 | FR | 61.03 | 862.27 | 862.27 | 865.7 | 3.43 | 100% |
| 27 | NL | 58.93 | 277.27 | 277.27 | 640.78 | 363.51 | 100% |
| 28 | DE | 58.17 | 786.09 | 786.09 | 817.19 | 31.1 | 100% |
| 29 | GB | 57.54 | 513.84 | 513.84 | 638.38 | 124.54 | 100% |
| 30 | FR | 57.46 | 547.4 | 547.4 | 655.26 | 107.87 | 100% |
| 31 | DE | 57.09 | 298.3 | 298.3 | 717.35 | 419.05 | 100% |
| 32 | AU | 56.37 | 675.26 | 675.26 | 749.94 | 74.68 | 100% |
| 33 | FR | 55.32 | 1090.2 | 1090.2 | 1106.14 | 15.94 | 100% |
| 34 | US | 54.83 | 700.02 | 700.02 | 750.73 | 50.71 | 80% |
| 35 | AU | 54.29 | 1011.83 | 1011.83 | 1043.31 | 31.47 | 100% |
| 36 | SE | 53.21 | 766.92 | 766.92 | 859.76 | 92.84 | 100% |
| 37 | FI | 53.05 | 386.39 | 386.39 | 863.8 | 477.4 | 100% |
| 38 | DE | 52.07 | 584.93 | 584.93 | 807.91 | 222.98 | 100% |
| 39 | DE | 50.85 | 685.96 | 685.96 | 871.12 | 185.16 | 100% |
| 40 | SG | 50.43 | 1361.66 | 1361.66 | 1390.25 | 28.59 | 100% |
| 41 | NL | 49.96 | 790.69 | 790.69 | 941.31 | 150.61 | 100% |
| 42 | FR | 48.82 | 442.93 | 442.93 | 1165.06 | 722.13 | 100% |
| 43 | NL | 47.25 | 952.59 | 952.59 | 1103.39 | 150.81 | 100% |
| 44 | US | 46.03 | 800.71 | 800.71 | 1093.74 | 293.03 | 100% |
| 45 | NL | 45.70 | 1038.4 | 1038.4 | 1198.5 | 160.1 | 100% |
| 46 | FI | 45.61 | 719.87 | 719.87 | 1135.54 | 415.67 | 100% |
| 47 | NL | 44.64 | 654.71 | 654.71 | 1285.95 | 631.24 | 100% |
| 48 | GB | 43.02 | 957.96 | 957.96 | 1283.24 | 325.28 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 187 | 83 | 39 | 9 | 7 | 8.4% | OK |
| miladtahanian/sub.txt | 190 | 127 | 17 | 6 | 0 | 0.0% | OK |
| rtwo2/top.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| R3ZARAHIMI/Original-Configs.txt | 138 | 53 | 15 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 29 | 8 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 150 | 59 | 4 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| teknovpnhub/test2 | 5640 | 2173 | 29 | 1 | 1 | 0.0% | OK |
| iampedii/base64.txt | 98 | 28 | 14 | 4 | 2 | 7.1% | OK |
| Au1rxx/v2ray-base64.txt | 1510 | 188 | 105 | 3 | 3 | 1.6% | OK |
| 0xRadikal/configs.txt | 948 | 128 | 84 | 13 | 12 | 9.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6009 | 670 | 34 | 6 | 3 | 0.4% | OK |
| F0rc3Run/proxies.txt | 87 | 3 | 2 | 1 | 0 | 0.0% | OK |
| Delta-Kronecker/vless.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| ermaozi/v2ray.txt | 272 | 164 | 9 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2351 | 410 | 49 | 2 | 1 | 0.2% | OK |
| Farid-Karimi/mixed_iran.txt | 491 | 94 | 21 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 272 | 97 | 11 | 4 | 1 | 1.0% | OK |
| roosterkid/V2RAY_BASE64.txt | 29 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MhdiTaheri/mix.txt | 358 | 62 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 432 | 124 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1326 | 399 | 70 | 2 | 0 | 0.0% | OK |
| Mosifree/Reality | 209 | 33 | 0 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 814 | 184 | 58 | 15 | 6 | 3.3% | OK |
| patterniha/configs.txt | 102 | 0 | 0 | 0 | 0 | 0.0% | OK |
| mheidari98/vless | 8742 | 4270 | 198 | 29 | 12 | 0.3% | OK |
| mehrtat/vless.txt | 68 | 4 | 1 | 0 | 0 | 0.0% | OK |
| MatinGhanbari/vless.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt