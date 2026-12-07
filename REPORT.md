# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47833897192
- **Date UTC:** 2026-12-07 13:55
- **Duration:** 10.22 min
- **Runtime Budget:** 10.22 / 90.0 min (11.4%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=393, ws_non_443=1031
- TCP precheck: dropped=496 (reachable endpoints: 3238/3630 in 13.29s)
- Tested: 5018
- Alive: 514
- Allowed country: 369
- Iran alive: 0
- Gemini pass: 147
- Quality fail: 68 (dl=4, jitter=9, ka=51, up=4)
- Sustained fail: 2 (drop=2)
- Low score reject: 12
- Egress IP dedup: 15
- GreyNoise reject: 0
- Timeouts: 1504 (ping=1492, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 86 | Ping conn errors: 2848
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 50 (Gemini: 50, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 674.07 ms
- Median P95: 927.49 ms
- Median jitter: 90.78 ms
- Mean probe success rate: 86.2%
- Mean Gemini quality score: 63.74

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2848 |
| PING_TIMEOUT | 1492 |
| GEMINI_BLOCKED | 203 |
| OTHER_COUNTRY | 145 |
| XRAY_CONFIG_ERROR | 86 |
| HIGH_JITTER | 78 |
| PASS_GEMINI | 77 |
| GEMINI_QFAIL | 68 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_NET_ERR_35 | 7 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 79 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 6 |
| common/errors: The feature gRPC transport (with unnecessary costs, etc.) is deprecated, not recommended for using and might be removed. Plea | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 16 |
| vless | reality | tcp | other | 10 |
| vless | tls | ws | 443 | 5 |
| vless | tls | xhttp | 443 | 4 |
| vless | reality | xhttp | 443 | 3 |
| vmess | tls | tcp | other | 2 |
| vless | tls | xhttp | other | 2 |
| vless | reality | xhttp | other | 2 |
| vless | tls | tcp | 443 | 1 |
| vless | tls | tcp | other | 1 |
| vless | reality | grpc | other | 1 |
| trojan | tls | tcp | 443 | 1 |
| vless | tls | grpc | 443 | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 91.87 | 76.17 | 76.17 | 79.22 | 3.05 | 100% |
| 2 | US | 83.38 | 187.76 | 187.76 | 192.22 | 4.46 | 100% |
| 3 | US | 81.75 | 181.75 | 181.75 | 197.02 | 15.27 | 100% |
| 4 | CA | 80.92 | 161.91 | 161.91 | 190.77 | 28.86 | 100% |
| 5 | US | 77.56 | 151.53 | 151.53 | 215.85 | 64.32 | 100% |
| 6 | US | 77.54 | 197.1 | 197.1 | 234.81 | 37.71 | 100% |
| 7 | NL | 73.70 | 368.68 | 368.68 | 375.84 | 7.16 | 100% |
| 8 | FI | 71.44 | 428.87 | 428.87 | 435.69 | 6.82 | 100% |
| 9 | GB | 71.35 | 350.31 | 350.31 | 376.66 | 26.35 | 100% |
| 10 | DE | 71.05 | 415.91 | 415.91 | 427.48 | 11.58 | 100% |
| 11 | DE | 71.01 | 464.84 | 464.84 | 467.39 | 2.55 | 100% |
| 12 | US | 70.80 | 272.6 | 272.6 | 335.31 | 62.7 | 100% |
| 13 | US | 70.69 | 449.63 | 449.63 | 456.49 | 6.86 | 100% |
| 14 | FR | 70.62 | 375.08 | 375.08 | 399.35 | 24.28 | 100% |
| 15 | DE | 70.19 | 445.13 | 445.13 | 455.62 | 10.48 | 100% |
| 16 | US | 69.23 | 430.16 | 430.16 | 449.73 | 19.56 | 100% |
| 17 | FI | 69.16 | 477.81 | 477.81 | 487.85 | 10.04 | 100% |
| 18 | CH | 69.03 | 462.46 | 462.46 | 476.21 | 13.76 | 100% |
| 19 | US | 68.84 | 310.15 | 310.15 | 375.06 | 64.91 | 100% |
| 20 | SE | 68.84 | 504.86 | 504.86 | 511.86 | 7.0 | 100% |
| 21 | DE | 67.62 | 443.08 | 443.08 | 470.7 | 27.62 | 100% |
| 22 | DE | 66.08 | 460.33 | 460.33 | 495.37 | 35.03 | 100% |
| 23 | TR | 65.81 | 557.61 | 557.61 | 573.01 | 15.4 | 100% |
| 24 | NL | 64.74 | 565.19 | 565.19 | 586.13 | 20.95 | 100% |
| 25 | NL | 64.36 | 451.1 | 451.1 | 504.87 | 53.77 | 100% |
| 26 | GB | 64.33 | 406.1 | 406.1 | 478.34 | 72.24 | 100% |
| 27 | US | 63.50 | 446.76 | 446.76 | 511.7 | 64.94 | 100% |
| 28 | FR | 63.42 | 435.92 | 435.92 | 506.31 | 70.39 | 100% |
| 29 | NL | 62.38 | 222.47 | 222.47 | 540.76 | 318.29 | 100% |
| 30 | AU | 62.13 | 804.36 | 804.36 | 807.65 | 3.3 | 100% |
| 31 | DE | 60.98 | 737.37 | 737.37 | 755.28 | 17.91 | 100% |
| 32 | FI | 58.12 | 534.25 | 534.25 | 637.05 | 102.8 | 100% |
| 33 | SG | 58.09 | 1013.14 | 1013.14 | 1019.11 | 5.96 | 100% |
| 34 | SG | 57.62 | 970.23 | 970.23 | 982.58 | 12.35 | 100% |
| 35 | DE | 57.54 | 437.3 | 437.3 | 618.75 | 181.44 | 100% |
| 36 | FI | 57.51 | 256.79 | 256.79 | 763.8 | 507.01 | 100% |
| 37 | GB | 56.32 | 276.97 | 276.97 | 810.45 | 533.49 | 100% |
| 38 | US | 54.86 | 720.52 | 720.52 | 802.52 | 82.0 | 100% |
| 39 | NL | 54.45 | 436.86 | 436.86 | 732.49 | 295.62 | 100% |
| 40 | GB | 54.38 | 636.68 | 636.68 | 759.84 | 123.16 | 100% |
| 41 | DE | 52.82 | 834.3 | 834.3 | 913.48 | 79.18 | 100% |
| 42 | SG | 52.60 | 964.62 | 964.62 | 1019.06 | 54.44 | 100% |
| 43 | US | 52.39 | 1068.35 | 1068.35 | 1109.57 | 41.22 | 100% |
| 44 | SG | 51.12 | 1011.88 | 1011.88 | 1075.48 | 63.59 | 100% |
| 45 | FI | 50.25 | 851.49 | 851.49 | 969.94 | 118.46 | 100% |
| 46 | SG | 49.89 | 1281.63 | 1281.63 | 1322.12 | 40.48 | 100% |
| 47 | AE | 46.83 | 1681.65 | 1681.65 | 1717.55 | 35.9 | 100% |
| 48 | FI | 46.51 | 789.74 | 789.74 | 1067.74 | 278.0 | 100% |
| 49 | TR | 46.17 | 739.39 | 739.39 | 1089.28 | 349.89 | 100% |
| 50 | FI | 45.08 | 1073.1 | 1073.1 | 1237.78 | 164.68 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 228 | 122 | 40 | 9 | 4 | 3.3% | OK |
| miladtahanian/sub.txt | 214 | 146 | 29 | 22 | 1 | 0.7% | OK |
| R3ZARAHIMI/Original-Configs.txt | 131 | 48 | 10 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 25 | 3 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 123 | 54 | 5 | 1 | 1 | 1.9% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 95 | 57 | 22 | 11 | 4 | 7.0% | OK |
| Au1rxx/v2ray-base64.txt | 1451 | 164 | 53 | 8 | 4 | 2.4% | OK |
| 0xRadikal/configs.txt | 732 | 102 | 62 | 15 | 9 | 8.8% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5858 | 502 | 16 | 3 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 75 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 185 | 86 | 4 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2220 | 360 | 19 | 5 | 3 | 0.8% | OK |
| Farid-Karimi/mixed_iran.txt | 480 | 105 | 11 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 85 | 2 | 1 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1400 | 445 | 16 | 4 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 761 | 267 | 33 | 15 | 1 | 0.4% | OK |
| mheidari98/vless | 8760 | 4329 | 192 | 52 | 21 | 0.5% | OK |
| mehrtat/vless.txt | 77 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt