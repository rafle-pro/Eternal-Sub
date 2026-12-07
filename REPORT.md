# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47776357198
- **Date UTC:** 2026-12-07 08:09
- **Duration:** 10.15 min
- **Runtime Budget:** 10.15 / 90.0 min (11.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=396, ws_non_443=986
- TCP precheck: dropped=542 (reachable endpoints: 3105/3526 in 11.97s)
- Tested: 4815
- Alive: 643
- Allowed country: 490
- Iran alive: 0
- Gemini pass: 216
- Quality fail: 99 (dl=9, jitter=25, ka=63, up=2)
- Sustained fail: 6 (drop=6)
- Low score reject: 12
- Egress IP dedup: 25
- GreyNoise reject: 0
- Timeouts: 1338 (ping=1317, xray_port=0, gemini=21, in-flight=0)
- Xray config errors: 78 | Ping conn errors: 2710
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 74 (Gemini: 74, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 661.28 ms
- Median P95: 867.66 ms
- Median jitter: 87.48 ms
- Mean probe success rate: 88.0%
- Mean Gemini quality score: 63.25

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2710 |
| PING_TIMEOUT | 1317 |
| GEMINI_BLOCKED | 248 |
| OTHER_COUNTRY | 153 |
| PASS_GEMINI | 111 |
| GEMINI_QFAIL | 99 |
| XRAY_CONFIG_ERROR | 78 |
| HIGH_JITTER | 67 |
| GEMINI_TIMEOUT | 21 |
| GEMINI_SUSTAIN_FAIL | 6 |
| GEMINI_NET_ERR_35 | 5 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 69 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 7 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 28 |
| vless | reality | tcp | 443 | 20 |
| vless | reality | tcp | other | 10 |
| vmess | tls | tcp | other | 4 |
| vless | reality | xhttp | 443 | 3 |
| vless | tls | xhttp | 443 | 3 |
| vless | tls | xhttp | other | 2 |
| vless | tls | tcp | 443 | 1 |
| vless | reality | grpc | 443 | 1 |
| vless | reality | grpc | other | 1 |
| vless | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | CA | 93.41 | 64.33 | 64.33 | 65.1 | 0.77 | 100% |
| 2 | US | 89.27 | 107.38 | 107.38 | 110.59 | 3.21 | 100% |
| 3 | US | 88.78 | 108.39 | 108.39 | 113.57 | 5.18 | 100% |
| 4 | US | 84.22 | 186.78 | 186.78 | 187.55 | 0.78 | 100% |
| 5 | US | 82.36 | 68.74 | 68.74 | 148.76 | 80.02 | 100% |
| 6 | CA | 80.51 | 209.04 | 209.04 | 221.84 | 12.79 | 100% |
| 7 | US | 80.37 | 169.93 | 169.93 | 198.98 | 29.05 | 100% |
| 8 | US | 79.53 | 250.79 | 250.79 | 256.29 | 5.5 | 100% |
| 9 | US | 79.36 | 274.11 | 274.11 | 274.56 | 0.45 | 100% |
| 10 | US | 74.40 | 319.69 | 319.69 | 334.77 | 15.08 | 100% |
| 11 | US | 73.49 | 251.93 | 251.93 | 298.17 | 46.24 | 100% |
| 12 | DE | 71.51 | 439.54 | 439.54 | 444.02 | 4.48 | 100% |
| 13 | US | 71.15 | 255.13 | 255.13 | 323.66 | 68.54 | 100% |
| 14 | DE | 70.99 | 457.94 | 457.94 | 461.77 | 3.83 | 100% |
| 15 | NL | 70.62 | 408.0 | 408.0 | 423.92 | 15.92 | 100% |
| 16 | DE | 70.57 | 454.27 | 454.27 | 460.93 | 6.66 | 100% |
| 17 | DE | 69.77 | 434.71 | 434.71 | 449.82 | 15.12 | 100% |
| 18 | DE | 69.23 | 514.63 | 514.63 | 518.02 | 3.39 | 100% |
| 19 | NL | 69.19 | 493.45 | 493.45 | 500.5 | 7.05 | 100% |
| 20 | FR | 69.14 | 407.55 | 407.55 | 433.43 | 25.88 | 100% |
| 21 | GB | 68.95 | 382.41 | 382.41 | 417.09 | 34.68 | 100% |
| 22 | DE | 68.81 | 461.83 | 461.83 | 477.08 | 15.25 | 100% |
| 23 | DE | 67.89 | 533.41 | 533.41 | 540.81 | 7.39 | 100% |
| 24 | FR | 67.63 | 442.5 | 442.5 | 470.21 | 27.71 | 100% |
| 25 | FR | 67.36 | 460.87 | 460.87 | 485.97 | 25.09 | 100% |
| 26 | DE | 67.34 | 491.68 | 491.68 | 509.98 | 18.3 | 100% |
| 27 | DE | 66.52 | 495.51 | 495.51 | 518.5 | 22.99 | 100% |
| 28 | TR | 66.18 | 621.33 | 621.33 | 624.91 | 3.57 | 100% |
| 29 | DE | 65.41 | 462.13 | 462.13 | 502.29 | 40.16 | 100% |
| 30 | FI | 65.13 | 459.38 | 459.38 | 502.93 | 43.55 | 100% |
| 31 | CH | 64.87 | 484.84 | 484.84 | 523.28 | 38.44 | 100% |
| 32 | DE | 64.81 | 532.81 | 532.81 | 559.92 | 27.11 | 100% |
| 33 | FR | 64.65 | 488.66 | 488.66 | 527.97 | 39.31 | 100% |
| 34 | FR | 64.23 | 543.88 | 543.88 | 572.89 | 29.01 | 100% |
| 35 | NL | 63.82 | 640.5 | 640.5 | 654.55 | 14.04 | 100% |
| 36 | DE | 63.65 | 615.64 | 615.64 | 634.82 | 19.18 | 100% |
| 37 | DE | 63.42 | 477.79 | 477.79 | 532.22 | 54.43 | 100% |
| 38 | US | 62.14 | 193.26 | 193.26 | 461.33 | 268.07 | 80% |
| 39 | FI | 61.78 | 498.35 | 498.35 | 563.88 | 65.53 | 100% |
| 40 | GB | 61.73 | 233.91 | 233.91 | 556.51 | 322.6 | 100% |
| 41 | SG | 60.55 | 886.54 | 886.54 | 890.21 | 3.67 | 100% |
| 42 | DE | 60.02 | 566.85 | 566.85 | 629.67 | 62.82 | 100% |
| 43 | US | 59.59 | 798.35 | 798.35 | 817.26 | 18.9 | 100% |
| 44 | NL | 59.22 | 547.42 | 547.42 | 627.39 | 79.98 | 100% |
| 45 | SG | 58.77 | 878.43 | 878.43 | 893.02 | 14.6 | 100% |
| 46 | NL | 58.41 | 229.18 | 229.18 | 760.47 | 531.29 | 100% |
| 47 | US | 58.06 | 275.12 | 275.12 | 545.72 | 270.59 | 80% |
| 48 | DE | 57.84 | 615.87 | 615.87 | 689.88 | 74.01 | 100% |
| 49 | DE | 57.77 | 541.48 | 541.48 | 646.82 | 105.34 | 100% |
| 50 | DE | 56.93 | 547.2 | 547.2 | 665.08 | 117.87 | 100% |
| 51 | DE | 56.89 | 520.16 | 520.16 | 654.56 | 134.4 | 100% |
| 52 | DE | 56.43 | 554.2 | 554.2 | 678.21 | 124.01 | 100% |
| 53 | US | 56.18 | 339.01 | 339.01 | 580.56 | 241.55 | 80% |
| 54 | US | 56.09 | 1079.76 | 1079.76 | 1091.75 | 11.99 | 100% |
| 55 | DE | 55.85 | 554.03 | 554.03 | 690.42 | 136.39 | 100% |
| 56 | DE | 55.29 | 552.54 | 552.54 | 702.98 | 150.44 | 100% |
| 57 | NL | 55.25 | 662.35 | 662.35 | 758.21 | 95.86 | 100% |
| 58 | DE | 55.06 | 694.27 | 694.27 | 781.69 | 87.41 | 100% |
| 59 | SG | 54.91 | 1173.68 | 1173.68 | 1185.47 | 11.79 | 100% |
| 60 | SG | 54.42 | 910.37 | 910.37 | 954.81 | 44.44 | 100% |
| 61 | FR | 54.34 | 1181.35 | 1181.35 | 1196.12 | 14.78 | 100% |
| 62 | SE | 53.98 | 952.91 | 952.91 | 995.04 | 42.14 | 100% |
| 63 | DE | 53.46 | 902.65 | 902.65 | 958.6 | 55.95 | 100% |
| 64 | GB | 51.89 | 626.78 | 626.78 | 820.78 | 194.0 | 100% |
| 65 | NL | 51.15 | 557.06 | 557.06 | 849.14 | 292.08 | 100% |
| 66 | SG | 50.66 | 1583.92 | 1583.92 | 1596.79 | 12.87 | 100% |
| 67 | SG | 49.84 | 1128.14 | 1128.14 | 1188.14 | 59.99 | 100% |
| 68 | FI | 48.70 | 697.93 | 697.93 | 954.87 | 256.94 | 100% |
| 69 | NL | 47.95 | 656.61 | 656.61 | 997.96 | 341.35 | 100% |
| 70 | FR | 47.17 | 1185.94 | 1185.94 | 1273.49 | 87.55 | 100% |
| 71 | US | 46.73 | 983.9 | 983.9 | 1136.34 | 152.44 | 100% |
| 72 | AE | 46.16 | 1654.95 | 1654.95 | 1699.07 | 44.12 | 100% |
| 73 | US | 45.36 | 732.79 | 732.79 | 973.96 | 241.17 | 80% |
| 74 | NL | 45.10 | 1005.82 | 1005.82 | 1199.33 | 193.5 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 148 | 67 | 36 | 9 | 6 | 9.0% | OK |
| miladtahanian/sub.txt | 194 | 147 | 32 | 23 | 3 | 2.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 131 | 51 | 18 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 36 | 4 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 123 | 57 | 7 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 190 | 91 | 50 | 15 | 4 | 4.4% | OK |
| Au1rxx/v2ray-base64.txt | 1455 | 119 | 40 | 5 | 2 | 1.7% | OK |
| 0xRadikal/configs.txt | 881 | 136 | 87 | 21 | 10 | 7.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5876 | 445 | 12 | 4 | 2 | 0.4% | OK |
| F0rc3Run/proxies.txt | 75 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 208 | 95 | 3 | 1 | 1 | 1.1% | OK |
| ninjastrikers/all.txt | 2220 | 338 | 28 | 5 | 2 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 480 | 95 | 15 | 7 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 85 | 4 | 4 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1400 | 445 | 27 | 9 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1314 | 637 | 79 | 56 | 22 | 3.5% | OK |
| mheidari98/vless | 8458 | 3864 | 205 | 56 | 22 | 0.6% | OK |
| mehrtat/vless.txt | 64 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt