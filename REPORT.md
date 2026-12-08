# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/48072781188
- **Date UTC:** 2026-12-08 13:51
- **Duration:** 10.69 min
- **Runtime Budget:** 10.69 / 90.0 min (11.9%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=389, ws_non_443=880
- TCP precheck: dropped=587 (reachable endpoints: 3159/3590 in 23.61s)
- Tested: 4839
- Alive: 512
- Allowed country: 389
- Iran alive: 1
- Gemini pass: 172
- Quality fail: 65 (dl=6, jitter=5, ka=50, up=4)
- Sustained fail: 6 (drop=6)
- Low score reject: 21
- Egress IP dedup: 16
- GreyNoise reject: 1
- Timeouts: 1471 (ping=1458, xray_port=0, gemini=13, in-flight=0)
- Xray config errors: 84 | Ping conn errors: 2705
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 64 (Gemini: 64, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 826.78 ms
- Median P95: 1051.09 ms
- Median jitter: 104.67 ms
- Mean probe success rate: 85.0%
- Mean Gemini quality score: 62.83

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2705 |
| PING_TIMEOUT | 1458 |
| GEMINI_BLOCKED | 200 |
| OTHER_COUNTRY | 122 |
| PASS_GEMINI | 102 |
| XRAY_CONFIG_ERROR | 84 |
| HIGH_JITTER | 80 |
| GEMINI_QFAIL | 64 |
| GEMINI_TIMEOUT | 13 |
| GEMINI_SUSTAIN_FAIL | 6 |
| GEMINI_NET_ERR_35 | 4 |
| IRAN_QFAIL | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 80 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 21 |
| vless | reality | tcp | other | 13 |
| vless | tls | ws | 443 | 12 |
| vless | reality | xhttp | other | 5 |
| vless | reality | xhttp | 443 | 3 |
| vless | tls | xhttp | 443 | 3 |
| vmess | tls | tcp | other | 2 |
| vless | reality | grpc | other | 2 |
| vless | reality | grpc | 443 | 2 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 95.04 | 46.02 | 46.02 | 47.03 | 1.02 | 100% |
| 2 | US | 86.88 | 106.76 | 106.76 | 122.75 | 15.99 | 100% |
| 3 | US | 86.81 | 104.57 | 104.57 | 121.98 | 17.41 | 100% |
| 4 | US | 85.31 | 154.01 | 154.01 | 159.87 | 5.87 | 100% |
| 5 | US | 81.54 | 145.58 | 145.58 | 177.97 | 32.39 | 100% |
| 6 | US | 81.19 | 120.72 | 120.72 | 170.45 | 49.72 | 100% |
| 7 | US | 81.02 | 106.5 | 106.5 | 167.98 | 61.48 | 100% |
| 8 | US | 78.15 | 276.78 | 276.78 | 282.46 | 5.68 | 100% |
| 9 | US | 77.86 | 187.73 | 187.73 | 227.45 | 39.72 | 100% |
| 10 | US | 75.88 | 129.13 | 129.13 | 234.21 | 105.08 | 100% |
| 11 | US | 75.25 | 331.67 | 331.67 | 338.94 | 7.27 | 100% |
| 12 | US | 72.46 | 100.55 | 100.55 | 318.94 | 218.4 | 100% |
| 13 | US | 71.57 | 136.65 | 136.65 | 314.22 | 177.57 | 100% |
| 14 | CA | 69.30 | 508.08 | 508.08 | 512.17 | 4.09 | 100% |
| 15 | NL | 66.06 | 554.64 | 554.64 | 568.98 | 14.34 | 100% |
| 16 | NL | 65.88 | 588.03 | 588.03 | 597.94 | 9.92 | 100% |
| 17 | FR | 65.71 | 644.36 | 644.36 | 647.34 | 2.99 | 100% |
| 18 | FR | 65.39 | 637.05 | 637.05 | 642.64 | 5.59 | 100% |
| 19 | GB | 64.99 | 577.92 | 577.92 | 594.9 | 16.98 | 100% |
| 20 | GB | 64.68 | 536.8 | 536.8 | 563.99 | 27.19 | 100% |
| 21 | FR | 64.12 | 640.12 | 640.12 | 652.43 | 12.31 | 100% |
| 22 | US | 64.11 | 394.61 | 394.61 | 475.31 | 80.7 | 100% |
| 23 | DE | 64.11 | 700.51 | 700.51 | 704.91 | 4.4 | 100% |
| 24 | DE | 63.41 | 736.84 | 736.84 | 740.7 | 3.86 | 100% |
| 25 | SE | 63.17 | 610.72 | 610.72 | 634.07 | 23.35 | 100% |
| 26 | DE | 62.29 | 722.16 | 722.16 | 733.94 | 11.79 | 100% |
| 27 | FI | 62.07 | 727.09 | 727.09 | 739.55 | 12.46 | 100% |
| 28 | FI | 61.93 | 721.22 | 721.22 | 735.34 | 14.12 | 100% |
| 29 | DE | 61.91 | 757.3 | 757.3 | 766.99 | 9.68 | 100% |
| 30 | DE | 61.74 | 694.45 | 694.45 | 713.59 | 19.14 | 100% |
| 31 | DE | 61.16 | 725.81 | 725.81 | 744.21 | 18.41 | 100% |
| 32 | US | 61.12 | 572.94 | 572.94 | 622.01 | 49.07 | 100% |
| 33 | NL | 61.04 | 719.16 | 719.16 | 739.3 | 20.14 | 100% |
| 34 | US | 60.60 | 350.69 | 350.69 | 532.89 | 182.2 | 100% |
| 35 | US | 60.20 | 772.27 | 772.27 | 790.56 | 18.29 | 100% |
| 36 | CA | 60.09 | 271.15 | 271.15 | 590.4 | 319.25 | 100% |
| 37 | US | 60.05 | 547.21 | 547.21 | 616.26 | 69.05 | 100% |
| 38 | NL | 59.71 | 543.35 | 543.35 | 618.21 | 74.86 | 100% |
| 39 | FI | 59.47 | 815.19 | 815.19 | 832.73 | 17.54 | 100% |
| 40 | DE | 59.13 | 753.41 | 753.41 | 782.17 | 28.75 | 100% |
| 41 | CH | 58.08 | 738.16 | 738.16 | 778.49 | 40.33 | 100% |
| 42 | SE | 57.88 | 736.54 | 736.54 | 778.97 | 42.43 | 100% |
| 43 | AU | 57.55 | 932.03 | 932.03 | 948.64 | 16.61 | 100% |
| 44 | DE | 57.16 | 868.88 | 868.88 | 895.85 | 26.97 | 100% |
| 45 | TR | 56.61 | 886.18 | 886.18 | 915.07 | 28.88 | 100% |
| 46 | DE | 56.40 | 741.8 | 741.8 | 798.28 | 56.48 | 100% |
| 47 | US | 55.41 | 393.54 | 393.54 | 710.91 | 317.36 | 100% |
| 48 | DE | 54.52 | 342.91 | 342.91 | 821.5 | 478.59 | 100% |
| 49 | DE | 54.29 | 826.78 | 826.78 | 888.41 | 61.63 | 100% |
| 50 | CH | 53.95 | 789.68 | 789.68 | 864.7 | 75.01 | 100% |
| 51 | DE | 53.39 | 891.49 | 891.49 | 950.33 | 58.84 | 100% |
| 52 | DE | 53.14 | 1052.81 | 1052.81 | 1089.14 | 36.33 | 100% |
| 53 | NL | 53.02 | 609.38 | 609.38 | 781.63 | 172.25 | 100% |
| 54 | TR | 52.83 | 838.83 | 838.83 | 916.7 | 77.87 | 100% |
| 55 | NL | 52.60 | 382.3 | 382.3 | 905.8 | 523.5 | 100% |
| 56 | SG | 52.22 | 820.64 | 820.64 | 912.93 | 92.29 | 100% |
| 57 | FR | 51.82 | 612.65 | 612.65 | 820.27 | 207.61 | 100% |
| 58 | DE | 51.12 | 911.06 | 911.06 | 996.07 | 85.01 | 100% |
| 59 | DE | 50.90 | 719.38 | 719.38 | 882.33 | 162.94 | 100% |
| 60 | SG | 50.79 | 892.21 | 892.21 | 987.67 | 95.45 | 100% |
| 61 | DE | 49.72 | 756.46 | 756.46 | 932.03 | 175.57 | 100% |
| 62 | GB | 48.98 | 655.39 | 655.39 | 941.31 | 285.92 | 100% |
| 63 | NL | 48.76 | 494.76 | 494.76 | 842.03 | 347.26 | 80% |
| 64 | SE | 47.58 | 1173.82 | 1173.82 | 1257.08 | 83.26 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 124 | 47 | 28 | 6 | 3 | 6.4% | OK |
| miladtahanian/sub.txt | 217 | 157 | 38 | 29 | 1 | 0.6% | OK |
| R3ZARAHIMI/Original-Configs.txt | 125 | 34 | 11 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 26 | 6 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 125 | 55 | 3 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 64 | 15 | 7 | 4 | 4 | 26.7% | OK |
| Au1rxx/v2ray-base64.txt | 1396 | 73 | 29 | 2 | 1 | 1.4% | OK |
| 0xRadikal/configs.txt | 768 | 126 | 85 | 32 | 14 | 11.1% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5768 | 486 | 15 | 6 | 2 | 0.4% | OK |
| F0rc3Run/proxies.txt | 85 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 208 | 68 | 8 | 5 | 3 | 4.4% | OK |
| ninjastrikers/all.txt | 2211 | 352 | 22 | 5 | 2 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 779 | 152 | 26 | 6 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 119 | 70 | 16 | 3 | 2 | 2.9% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1433 | 504 | 13 | 5 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 780 | 257 | 52 | 21 | 8 | 3.1% | OK |
| mheidari98/vless | 8509 | 4230 | 156 | 46 | 23 | 0.5% | OK |
| mehrtat/vless.txt | 60 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt