# Github-Gemini — Build Report (v2.4)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50584993275
- **Date UTC:** 2026-12-20 05:26
- **Duration:** 10.73 min
- **Runtime Budget:** 10.73 / 90.0 min (11.9%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=474, ws_non_443=1146
- TCP precheck: dropped=798 (reachable endpoints: 3201/3900 in 29.56s)
- Tested: 5018
- Alive: 622
- Allowed country: 494
- Iran alive: 0
- Gemini pass: 212
- Quality fail: 82 (jitter=20, ka=61, up=1)
- Sustained fail: 6 (drop=6)
- Low score reject: 6
- Egress IP dedup: 24
- GreyNoise reject: 1
- Timeouts: 1237 (ping=1235, xray_port=0, singbox_port=0, gemini=2, in-flight=0)
- Core config errors: xray=102, sing-box=0 | Ping conn errors: 3012
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 93 (Gemini: 93, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 698.15 ms
- Median P95: 803.91 ms
- Median jitter: 49.9 ms
- Mean probe success rate: 91.6%
- Mean Gemini quality score: 62.09

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3012 |
| PING_TIMEOUT | 1235 |
| GEMINI_BLOCKED | 267 |
| OTHER_COUNTRY | 128 |
| PASS_GEMINI | 124 |
| XRAY_CONFIG_ERROR | 102 |
| GEMINI_QFAIL | 82 |
| HIGH_JITTER | 47 |
| GEMINI_NET_ERR_35 | 13 |
| GEMINI_SUSTAIN_FAIL | 6 |
| GEMINI_TIMEOUT | 2 |

## Top core startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 100 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 35 |
| vless | reality | tcp | 443 | 21 |
| vless | reality | tcp | other | 12 |
| vmess | tls | tcp | other | 10 |
| trojan | tls | ws | 443 | 7 |
| vless | reality | xhttp | 443 | 2 |
| vless | reality | xhttp | other | 2 |
| trojan | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | xhttp | other | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 88.03 | 127.82 | 127.82 | 129.58 | 1.76 | 100% |
| 2 | US | 86.18 | 120.22 | 120.22 | 134.31 | 14.09 | 100% |
| 3 | US | 85.77 | 131.02 | 131.02 | 142.98 | 11.96 | 100% |
| 4 | US | 85.67 | 148.09 | 148.09 | 154.17 | 6.09 | 100% |
| 5 | US | 83.50 | 153.45 | 153.45 | 169.33 | 15.88 | 100% |
| 6 | US | 82.45 | 155.64 | 155.64 | 177.02 | 21.38 | 100% |
| 7 | US | 80.03 | 180.44 | 180.44 | 207.18 | 26.74 | 100% |
| 8 | US | 78.24 | 260.38 | 260.38 | 270.02 | 9.64 | 100% |
| 9 | US | 77.72 | 251.03 | 251.03 | 266.39 | 15.36 | 100% |
| 10 | US | 77.25 | 178.77 | 178.77 | 228.67 | 49.9 | 100% |
| 11 | US | 75.84 | 325.53 | 325.53 | 331.18 | 5.65 | 100% |
| 12 | US | 75.46 | 324.26 | 324.26 | 332.2 | 7.94 | 100% |
| 13 | US | 75.42 | 106.4 | 106.4 | 246.6 | 140.2 | 100% |
| 14 | US | 73.39 | 334.62 | 334.62 | 351.86 | 17.24 | 100% |
| 15 | US | 72.37 | 341.35 | 341.35 | 363.26 | 21.9 | 100% |
| 16 | US | 71.61 | 323.24 | 323.24 | 356.37 | 33.12 | 100% |
| 17 | NL | 67.36 | 572.38 | 572.38 | 576.62 | 4.25 | 100% |
| 18 | FR | 66.97 | 595.43 | 595.43 | 598.46 | 3.03 | 100% |
| 19 | DE | 65.99 | 630.49 | 630.49 | 633.84 | 3.35 | 100% |
| 20 | NL | 65.81 | 618.02 | 618.02 | 623.99 | 5.97 | 100% |
| 21 | US | 65.20 | 592.48 | 592.48 | 605.7 | 13.21 | 100% |
| 22 | US | 65.16 | 587.9 | 587.9 | 602.09 | 14.19 | 100% |
| 23 | GB | 65.12 | 585.76 | 585.76 | 600.58 | 14.82 | 100% |
| 24 | SG | 65.10 | 684.89 | 684.89 | 686.11 | 1.22 | 100% |
| 25 | GB | 65.02 | 601.51 | 601.51 | 614.36 | 12.85 | 100% |
| 26 | GB | 64.86 | 605.05 | 605.05 | 618.29 | 13.24 | 100% |
| 27 | AU | 64.66 | 670.95 | 670.95 | 676.03 | 5.08 | 100% |
| 28 | DE | 64.64 | 697.96 | 697.96 | 699.93 | 1.97 | 100% |
| 29 | DE | 64.11 | 680.64 | 680.64 | 687.47 | 6.83 | 100% |
| 30 | GB | 63.68 | 583.21 | 583.21 | 608.13 | 24.93 | 100% |
| 31 | GB | 63.54 | 674.16 | 674.16 | 685.02 | 10.87 | 100% |
| 32 | DE | 63.19 | 609.65 | 609.65 | 633.01 | 23.36 | 100% |
| 33 | GB | 63.14 | 583.9 | 583.9 | 612.67 | 28.77 | 100% |
| 34 | NL | 62.83 | 771.95 | 771.95 | 775.01 | 3.06 | 100% |
| 35 | DE | 62.73 | 672.19 | 672.19 | 688.24 | 16.05 | 100% |
| 36 | DE | 61.97 | 688.9 | 688.9 | 707.4 | 18.5 | 100% |
| 37 | US | 61.80 | 380.06 | 380.06 | 507.84 | 127.78 | 100% |
| 38 | DE | 61.80 | 674.3 | 674.3 | 696.27 | 21.97 | 100% |
| 39 | NL | 61.30 | 712.63 | 712.63 | 732.05 | 19.42 | 100% |
| 40 | DE | 61.26 | 680.34 | 680.34 | 705.12 | 24.78 | 100% |
| 41 | NL | 60.82 | 583.92 | 583.92 | 633.06 | 49.14 | 100% |
| 42 | TR | 60.80 | 752.03 | 752.03 | 769.11 | 17.07 | 100% |
| 43 | DE | 60.61 | 716.55 | 716.55 | 740.17 | 23.61 | 100% |
| 44 | SG | 60.56 | 816.65 | 816.65 | 827.28 | 10.63 | 100% |
| 45 | DE | 60.44 | 713.01 | 713.01 | 738.38 | 25.37 | 100% |
| 46 | DE | 60.41 | 680.32 | 680.32 | 711.62 | 31.3 | 100% |
| 47 | DE | 60.41 | 702.21 | 702.21 | 729.6 | 27.39 | 100% |
| 48 | US | 60.08 | 315.51 | 315.51 | 471.21 | 155.7 | 80% |
| 49 | NL | 59.83 | 711.47 | 711.47 | 741.8 | 30.33 | 100% |
| 50 | NL | 59.39 | 606.64 | 606.64 | 664.63 | 57.99 | 100% |
| 51 | DE | 59.18 | 670.58 | 670.58 | 714.54 | 43.96 | 100% |
| 52 | DE | 59.13 | 616.79 | 616.79 | 674.78 | 58.0 | 100% |
| 53 | DE | 58.62 | 679.2 | 679.2 | 726.66 | 47.47 | 100% |
| 54 | DE | 58.51 | 663.56 | 663.56 | 715.92 | 52.36 | 100% |
| 55 | DE | 58.49 | 645.01 | 645.01 | 702.31 | 57.3 | 100% |
| 56 | DE | 58.17 | 770.47 | 770.47 | 804.16 | 33.69 | 100% |
| 57 | DE | 57.84 | 899.11 | 899.11 | 917.47 | 18.36 | 100% |
| 58 | DE | 57.80 | 696.12 | 696.12 | 748.06 | 51.94 | 100% |
| 59 | DE | 57.56 | 689.99 | 689.99 | 746.06 | 56.08 | 100% |
| 60 | DE | 57.53 | 693.25 | 693.25 | 748.85 | 55.6 | 100% |
| 61 | GB | 57.28 | 586.63 | 586.63 | 679.74 | 93.11 | 100% |
| 62 | FI | 57.08 | 730.74 | 730.74 | 782.35 | 51.61 | 100% |
| 63 | DE | 57.00 | 698.73 | 698.73 | 758.88 | 60.15 | 100% |
| 64 | US | 56.92 | 395.33 | 395.33 | 644.34 | 249.01 | 100% |
| 65 | NL | 56.84 | 1100.3 | 1100.3 | 1106.43 | 6.12 | 100% |
| 66 | US | 56.82 | 960.29 | 960.29 | 978.79 | 18.5 | 100% |
| 67 | TR | 56.66 | 779.5 | 779.5 | 825.25 | 45.75 | 100% |
| 68 | DE | 56.41 | 688.36 | 688.36 | 758.64 | 70.27 | 100% |
| 69 | DE | 56.22 | 876.01 | 876.01 | 909.48 | 33.47 | 100% |
| 70 | DE | 55.94 | 651.29 | 651.29 | 740.32 | 89.04 | 100% |
| 71 | DE | 55.71 | 680.77 | 680.77 | 762.93 | 82.16 | 100% |
| 72 | DE | 55.46 | 844.78 | 844.78 | 865.45 | 20.66 | 80% |
| 73 | DE | 55.44 | 663.13 | 663.13 | 755.62 | 92.49 | 100% |
| 74 | US | 55.27 | 966.0 | 966.0 | 995.16 | 29.16 | 100% |
| 75 | SG | 54.80 | 793.4 | 793.4 | 856.54 | 63.13 | 100% |
| 76 | FI | 54.48 | 681.0 | 681.0 | 782.82 | 101.82 | 100% |
| 77 | DE | 54.21 | 750.81 | 750.81 | 833.14 | 82.33 | 100% |
| 78 | DE | 53.89 | 738.9 | 738.9 | 829.89 | 90.99 | 100% |
| 79 | DE | 53.73 | 668.45 | 668.45 | 789.86 | 121.41 | 100% |
| 80 | DE | 53.71 | 721.43 | 721.43 | 821.33 | 99.9 | 100% |
| 81 | DE | 53.59 | 687.6 | 687.6 | 803.22 | 115.62 | 100% |
| 82 | AE | 53.50 | 1439.03 | 1439.03 | 1442.83 | 3.8 | 100% |
| 83 | DE | 53.32 | 631.9 | 631.9 | 781.72 | 149.82 | 100% |
| 84 | DE | 53.13 | 745.72 | 745.72 | 847.06 | 101.34 | 100% |
| 85 | DE | 52.64 | 674.85 | 674.85 | 817.18 | 142.33 | 100% |
| 86 | DE | 52.49 | 676.76 | 676.76 | 821.79 | 145.03 | 100% |
| 87 | DE | 52.17 | 1094.03 | 1094.03 | 1134.03 | 40.0 | 100% |
| 88 | DE | 51.27 | 832.25 | 832.25 | 892.97 | 60.72 | 80% |
| 89 | SE | 50.48 | 899.65 | 899.65 | 998.36 | 98.7 | 100% |
| 90 | TR | 50.05 | 784.31 | 784.31 | 935.8 | 151.49 | 100% |
| 91 | DE | 49.61 | 679.19 | 679.19 | 913.8 | 234.61 | 100% |
| 92 | SG | 49.14 | 993.6 | 993.6 | 1048.28 | 54.68 | 80% |
| 93 | SG | 46.71 | 868.27 | 868.27 | 1078.57 | 210.31 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 30 | 30 | 2 | 1 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 81 | 27 | 11 | 2 | 2 | 7.4% | OK |
| rtwo2/top.txt | 590 | 172 | 97 | 20 | 13 | 7.6% | OK |
| pourih/verified.txt | 749 | 63 | 22 | 11 | 10 | 15.9% | OK |
| miladtahanian/sub.txt | 196 | 66 | 6 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 130 | 26 | 9 | 3 | 2 | 7.7% | OK |
| roosterkid/V2RAY_RAW.txt | 89 | 1 | 1 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 128 | 57 | 2 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 434 | 36 | 10 | 2 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1660 | 24 | 9 | 1 | 1 | 4.2% | OK |
| 0xRadikal/configs.txt | 1802 | 71 | 49 | 12 | 7 | 9.9% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7787 | 476 | 11 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 302 | 2 | 1 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 259 | 84 | 2 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2270 | 185 | 10 | 1 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 283 | 30 | 11 | 2 | 1 | 3.3% | OK |
| liketolivefree/sub.txt | 361 | 62 | 13 | 3 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1467 | 539 | 8 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1400 | 715 | 136 | 98 | 29 | 4.1% | OK |
| mheidari98/vless | 7726 | 3344 | 122 | 31 | 13 | 0.4% | OK |
| mehrtat/vless.txt | 77 | 0 | 0 | 0 | 0 | 0.0% | OK |
| hamedcode/vless.txt | 6332 | 220 | 15 | 1 | 0 | 0.0% | OK |
| rtwo2/vless.txt | 1000 | 535 | 0 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 608 | 74 | 22 | 15 | 2.5% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt