# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47623756629
- **Date UTC:** 2026-12-06 07:47
- **Duration:** 10.44 min
- **Runtime Budget:** 10.44 / 90.0 min (11.6%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=397, ws_non_443=920
- TCP precheck: dropped=551 (reachable endpoints: 3045/3439 in 13.62s)
- Tested: 4786
- Alive: 638
- Allowed country: 474
- Iran alive: 0
- Gemini pass: 172
- Quality fail: 76 (dl=2, jitter=15, ka=58, up=1)
- Sustained fail: 4 (drop=4)
- Low score reject: 14
- Egress IP dedup: 12
- GreyNoise reject: 1
- Timeouts: 1291 (ping=1280, xray_port=0, gemini=11, in-flight=0)
- Xray config errors: 84 | Ping conn errors: 2713
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 65 (Gemini: 65, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 849.26 ms
- Median P95: 1029.39 ms
- Median jitter: 104.81 ms
- Mean probe success rate: 87.7%
- Mean Gemini quality score: 60.78

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2713 |
| PING_TIMEOUT | 1280 |
| GEMINI_BLOCKED | 283 |
| OTHER_COUNTRY | 164 |
| PASS_GEMINI | 92 |
| XRAY_CONFIG_ERROR | 84 |
| GEMINI_QFAIL | 76 |
| HIGH_JITTER | 71 |
| GEMINI_TIMEOUT | 11 |
| GEMINI_NET_ERR_35 | 8 |
| GEMINI_SUSTAIN_FAIL | 4 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 75 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 8 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 19 |
| vless | tls | ws | 443 | 16 |
| vless | reality | tcp | other | 12 |
| vless | tls | xhttp | 443 | 4 |
| vmess | tls | tcp | other | 3 |
| vless | reality | grpc | other | 2 |
| vless | reality | xhttp | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | reality | grpc | 443 | 2 |
| vless | tls | xhttp | other | 1 |
| trojan | tls | ws | 443 | 1 |
| vless | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 88.33 | 121.12 | 121.12 | 123.78 | 2.67 | 100% |
| 2 | US | 85.99 | 152.9 | 152.9 | 155.82 | 2.91 | 100% |
| 3 | US | 85.39 | 135.25 | 135.25 | 147.57 | 12.33 | 100% |
| 4 | US | 84.72 | 164.73 | 164.73 | 169.92 | 5.19 | 100% |
| 5 | US | 78.67 | 284.85 | 284.85 | 286.0 | 1.14 | 100% |
| 6 | US | 76.89 | 197.47 | 197.47 | 240.45 | 42.98 | 100% |
| 7 | US | 76.40 | 330.49 | 330.49 | 332.27 | 1.77 | 100% |
| 8 | US | 75.28 | 298.94 | 298.94 | 314.55 | 15.61 | 100% |
| 9 | US | 72.50 | 100.11 | 100.11 | 318.35 | 218.24 | 100% |
| 10 | US | 72.43 | 365.06 | 365.06 | 380.24 | 15.19 | 100% |
| 11 | GB | 68.97 | 525.39 | 525.39 | 528.44 | 3.05 | 100% |
| 12 | GB | 67.79 | 580.51 | 580.51 | 581.52 | 1.01 | 100% |
| 13 | DE | 67.42 | 572.91 | 572.91 | 576.8 | 3.89 | 100% |
| 14 | US | 67.12 | 381.94 | 381.94 | 433.22 | 51.28 | 100% |
| 15 | NL | 67.05 | 550.44 | 550.44 | 559.71 | 9.27 | 100% |
| 16 | DE | 66.75 | 589.43 | 589.43 | 594.43 | 5.0 | 100% |
| 17 | US | 66.39 | 591.28 | 591.28 | 597.9 | 6.62 | 100% |
| 18 | NL | 66.21 | 628.67 | 628.67 | 631.13 | 2.46 | 100% |
| 19 | NL | 64.65 | 595.09 | 595.09 | 611.25 | 16.16 | 100% |
| 20 | DE | 64.33 | 601.08 | 601.08 | 618.29 | 17.21 | 100% |
| 21 | FR | 64.29 | 674.2 | 674.2 | 680.85 | 6.65 | 100% |
| 22 | US | 63.62 | 485.12 | 485.12 | 535.11 | 49.99 | 100% |
| 23 | FR | 63.60 | 649.57 | 649.57 | 663.63 | 14.06 | 100% |
| 24 | NL | 63.57 | 647.24 | 647.24 | 661.79 | 14.55 | 100% |
| 25 | DE | 62.91 | 737.36 | 737.36 | 743.79 | 6.43 | 100% |
| 26 | US | 62.89 | 177.46 | 177.46 | 585.88 | 408.41 | 100% |
| 27 | DE | 62.74 | 727.93 | 727.93 | 736.43 | 8.5 | 100% |
| 28 | FR | 62.27 | 676.04 | 676.04 | 694.52 | 18.48 | 100% |
| 29 | GB | 61.56 | 707.57 | 707.57 | 726.01 | 18.43 | 100% |
| 30 | FR | 60.57 | 822.41 | 822.41 | 832.34 | 9.94 | 100% |
| 31 | SG | 59.72 | 777.77 | 777.77 | 798.56 | 20.78 | 100% |
| 32 | DE | 59.07 | 723.02 | 723.02 | 757.49 | 34.47 | 100% |
| 33 | DE | 59.05 | 655.68 | 655.68 | 704.34 | 48.66 | 100% |
| 34 | DE | 58.97 | 741.71 | 741.71 | 773.65 | 31.94 | 100% |
| 35 | DE | 57.84 | 765.52 | 765.52 | 802.88 | 37.36 | 100% |
| 36 | DE | 57.15 | 837.01 | 837.01 | 868.55 | 31.54 | 100% |
| 37 | SG | 57.09 | 805.42 | 805.42 | 842.5 | 37.08 | 100% |
| 38 | AU | 56.99 | 930.62 | 930.62 | 951.16 | 20.53 | 100% |
| 39 | FI | 56.91 | 787.88 | 787.88 | 829.61 | 41.74 | 100% |
| 40 | DE | 56.63 | 1011.92 | 1011.92 | 1026.54 | 14.61 | 100% |
| 41 | NL | 56.61 | 631.41 | 631.41 | 717.43 | 86.02 | 100% |
| 42 | SE | 56.09 | 1175.25 | 1175.25 | 1180.24 | 4.99 | 100% |
| 43 | TR | 54.76 | 862.86 | 862.86 | 912.05 | 49.19 | 100% |
| 44 | AE | 54.25 | 1276.87 | 1276.87 | 1285.53 | 8.66 | 100% |
| 45 | FR | 53.99 | 487.64 | 487.64 | 641.85 | 154.21 | 80% |
| 46 | DE | 53.97 | 774.47 | 774.47 | 853.29 | 78.83 | 100% |
| 47 | FR | 53.61 | 826.22 | 826.22 | 896.53 | 70.31 | 100% |
| 48 | DE | 52.65 | 794.23 | 794.23 | 887.61 | 93.38 | 100% |
| 49 | US | 51.84 | 1240.83 | 1240.83 | 1268.39 | 27.56 | 100% |
| 50 | FI | 51.53 | 430.96 | 430.96 | 918.33 | 487.37 | 100% |
| 51 | SG | 51.47 | 809.92 | 809.92 | 919.04 | 109.12 | 100% |
| 52 | DE | 51.03 | 705.66 | 705.66 | 872.84 | 167.18 | 100% |
| 53 | SE | 50.73 | 407.52 | 407.52 | 1030.61 | 623.1 | 100% |
| 54 | DE | 50.64 | 383.87 | 383.87 | 1095.88 | 712.01 | 100% |
| 55 | FI | 50.56 | 531.85 | 531.85 | 891.12 | 359.27 | 100% |
| 56 | SG | 50.56 | 1167.31 | 1167.31 | 1214.0 | 46.69 | 100% |
| 57 | DE | 49.73 | 801.99 | 801.99 | 953.24 | 151.25 | 100% |
| 58 | GB | 49.26 | 779.17 | 779.17 | 955.74 | 176.56 | 100% |
| 59 | DE | 49.23 | 729.61 | 729.61 | 939.05 | 209.44 | 100% |
| 60 | DE | 49.19 | 818.79 | 818.79 | 976.33 | 157.55 | 100% |
| 61 | DE | 48.91 | 778.95 | 778.95 | 966.74 | 187.78 | 100% |
| 62 | SG | 48.81 | 806.47 | 806.47 | 981.38 | 174.92 | 100% |
| 63 | NL | 48.54 | 716.14 | 716.14 | 963.61 | 247.47 | 100% |
| 64 | US | 46.57 | 1453.72 | 1453.72 | 1511.41 | 57.69 | 100% |
| 65 | DE | 45.24 | 948.27 | 948.27 | 1167.59 | 219.32 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 136 | 65 | 39 | 8 | 4 | 6.2% | OK |
| miladtahanian/sub.txt | 150 | 116 | 11 | 9 | 1 | 0.9% | OK |
| R3ZARAHIMI/Original-Configs.txt | 118 | 51 | 20 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 50 | 12 | 6 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 139 | 59 | 6 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 188 | 98 | 50 | 12 | 7 | 7.1% | OK |
| Au1rxx/v2ray-base64.txt | 1423 | 117 | 31 | 9 | 6 | 5.1% | OK |
| 0xRadikal/configs.txt | 1031 | 201 | 92 | 23 | 15 | 7.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5780 | 515 | 31 | 3 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 100 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 272 | 101 | 7 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2334 | 311 | 33 | 1 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 486 | 88 | 27 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 80 | 7 | 3 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1365 | 495 | 28 | 5 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 1367 | 602 | 89 | 53 | 8 | 1.3% | OK |
| mheidari98/vless | 8288 | 3680 | 160 | 45 | 23 | 0.6% | OK |
| mehrtat/vless.txt | 37 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt