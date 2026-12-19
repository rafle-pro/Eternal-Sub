# Github-Gemini — Build Report (v2.4)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50541887700
- **Date UTC:** 2026-12-19 21:38
- **Duration:** 10.18 min
- **Runtime Budget:** 10.18 / 90.0 min (11.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=471, ws_non_443=1002
- TCP precheck: dropped=806 (reachable endpoints: 3164/3864 in 29.3s)
- Tested: 4819
- Alive: 397
- Allowed country: 307
- Iran alive: 0
- Gemini pass: 73
- Quality fail: 10 (jitter=7, ka=3)
- Sustained fail: 3 (drop=3)
- Low score reject: 6
- Egress IP dedup: 11
- GreyNoise reject: 2
- Timeouts: 1484 (ping=1477, xray_port=0, singbox_port=0, gemini=7, in-flight=0)
- Core config errors: xray=90, sing-box=0 | Ping conn errors: 2799
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 41 (Gemini: 41, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 886.9 ms
- Median P95: 1176.24 ms
- Median jitter: 67.72 ms
- Mean probe success rate: 77.4%
- Mean Gemini quality score: 65.14

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2799 |
| PING_TIMEOUT | 1477 |
| GEMINI_BLOCKED | 215 |
| OTHER_COUNTRY | 90 |
| XRAY_CONFIG_ERROR | 90 |
| PASS_GEMINI | 60 |
| HIGH_JITTER | 56 |
| GEMINI_NET_ERR_35 | 12 |
| GEMINI_QFAIL | 10 |
| GEMINI_TIMEOUT | 7 |
| GEMINI_SUSTAIN_FAIL | 3 |

## Top core startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 88 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 16 |
| vless | reality | tcp | other | 10 |
| vmess | tls | tcp | other | 6 |
| vless | reality | xhttp | 443 | 3 |
| trojan | tls | tcp | other | 1 |
| anytls | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vless | reality | xhttp | other | 1 |
| vmess | tls | xhttp | other | 1 |
| vless | tls | ws | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 88.21 | 92.97 | 92.97 | 107.61 | 14.64 | 100% |
| 2 | US | 86.86 | 126.73 | 126.73 | 134.58 | 7.85 | 100% |
| 3 | US | 86.44 | 123.58 | 123.58 | 134.86 | 11.28 | 100% |
| 4 | US | 85.95 | 138.05 | 138.05 | 146.34 | 8.29 | 100% |
| 5 | US | 83.22 | 158.02 | 158.02 | 173.73 | 15.71 | 100% |
| 6 | US | 80.24 | 116.71 | 116.71 | 178.42 | 61.71 | 100% |
| 7 | US | 78.52 | 145.71 | 145.71 | 204.09 | 58.38 | 100% |
| 8 | US | 76.81 | 325.51 | 325.51 | 326.4 | 0.88 | 100% |
| 9 | US | 75.10 | 323.73 | 323.73 | 333.77 | 10.04 | 100% |
| 10 | US | 71.68 | 324.76 | 324.76 | 356.88 | 32.12 | 100% |
| 11 | US | 70.39 | 268.34 | 268.34 | 338.09 | 69.75 | 100% |
| 12 | NL | 67.14 | 597.32 | 597.32 | 599.25 | 1.94 | 100% |
| 13 | NL | 66.01 | 591.97 | 591.97 | 600.58 | 8.61 | 100% |
| 14 | US | 65.73 | 582.62 | 582.62 | 594.27 | 11.65 | 100% |
| 15 | FR | 65.43 | 612.46 | 612.46 | 621.28 | 8.82 | 100% |
| 16 | DE | 65.26 | 632.41 | 632.41 | 639.33 | 6.92 | 100% |
| 17 | SG | 65.17 | 675.03 | 675.03 | 677.03 | 2.0 | 100% |
| 18 | DE | 64.49 | 650.38 | 650.38 | 659.08 | 8.7 | 100% |
| 19 | NL | 64.17 | 580.29 | 580.29 | 602.31 | 22.02 | 100% |
| 20 | DE | 63.84 | 615.34 | 615.34 | 633.3 | 17.96 | 100% |
| 21 | US | 63.71 | 217.82 | 217.82 | 491.18 | 273.35 | 100% |
| 22 | DE | 63.67 | 613.52 | 613.52 | 632.89 | 19.38 | 100% |
| 23 | US | 63.53 | 591.92 | 591.92 | 616.2 | 24.28 | 100% |
| 24 | DE | 63.12 | 639.17 | 639.17 | 657.91 | 18.74 | 100% |
| 25 | AU | 62.59 | 667.19 | 667.19 | 684.92 | 17.72 | 100% |
| 26 | TR | 60.22 | 748.61 | 748.61 | 770.09 | 21.48 | 100% |
| 27 | DE | 59.59 | 728.81 | 728.81 | 758.02 | 29.21 | 100% |
| 28 | NL | 59.39 | 616.84 | 616.84 | 671.89 | 55.05 | 100% |
| 29 | NL | 59.07 | 624.81 | 624.81 | 681.22 | 56.41 | 100% |
| 30 | DE | 58.75 | 835.25 | 835.25 | 855.07 | 19.82 | 100% |
| 31 | NL | 57.38 | 735.72 | 735.72 | 783.18 | 47.47 | 100% |
| 32 | US | 57.06 | 918.43 | 918.43 | 939.88 | 21.45 | 100% |
| 33 | NL | 56.89 | 1088.75 | 1088.75 | 1095.45 | 6.69 | 100% |
| 34 | DE | 56.76 | 875.76 | 875.76 | 904.83 | 29.07 | 100% |
| 35 | TR | 54.80 | 808.62 | 808.62 | 868.31 | 59.69 | 100% |
| 36 | FI | 53.73 | 689.98 | 689.98 | 801.91 | 111.93 | 100% |
| 37 | DE | 52.04 | 819.96 | 819.96 | 915.5 | 95.54 | 100% |
| 38 | AE | 51.63 | 1456.57 | 1456.57 | 1470.2 | 13.63 | 100% |
| 39 | US | 51.26 | 1455.21 | 1455.21 | 1471.35 | 16.14 | 100% |
| 40 | SG | 47.51 | 1068.79 | 1068.79 | 1176.24 | 107.45 | 100% |
| 41 | DE | 47.44 | 669.64 | 669.64 | 1025.36 | 355.72 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 30 | 30 | 2 | 1 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 71 | 26 | 10 | 1 | 0 | 0.0% | OK |
| rtwo2/top.txt | 544 | 143 | 86 | 12 | 8 | 5.6% | OK |
| pourih/verified.txt | 678 | 27 | 21 | 7 | 4 | 14.8% | OK |
| miladtahanian/sub.txt | 203 | 68 | 10 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 132 | 25 | 4 | 2 | 2 | 8.0% | OK |
| roosterkid/V2RAY_RAW.txt | 58 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 127 | 60 | 1 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 332 | 10 | 4 | 1 | 1 | 10.0% | OK |
| Au1rxx/v2ray-base64.txt | 1676 | 23 | 5 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2061 | 111 | 35 | 9 | 7 | 6.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7681 | 461 | 9 | 1 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 303 | 2 | 2 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 202 | 61 | 4 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2226 | 192 | 11 | 1 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 206 | 28 | 3 | 1 | 1 | 3.6% | OK |
| liketolivefree/sub.txt | 361 | 62 | 9 | 2 | 1 | 1.6% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1467 | 518 | 10 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 901 | 218 | 21 | 7 | 2 | 0.9% | OK |
| mheidari98/vless | 7673 | 3584 | 92 | 17 | 9 | 0.3% | OK |
| mehrtat/vless.txt | 84 | 0 | 0 | 0 | 0 | 0.0% | OK |
| hamedcode/vless.txt | 6049 | 250 | 14 | 1 | 0 | 0.0% | OK |
| rtwo2/vless.txt | 1000 | 536 | 0 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 600 | 44 | 9 | 6 | 1.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt