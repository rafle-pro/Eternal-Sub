# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47023082414
- **Date UTC:** 2026-12-03 03:01
- **Duration:** 10.15 min
- **Runtime Budget:** 10.15 / 90.0 min (11.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=496, ws_non_443=700
- TCP precheck: dropped=736 (reachable endpoints: 2878/3405 in 17.22s)
- Tested: 4826
- Alive: 852
- Allowed country: 628
- Iran alive: 0
- Gemini pass: 183
- Quality fail: 92 (dl=8, jitter=14, ka=68, up=2)
- Sustained fail: 1 (drop=1)
- Low score reject: 12
- Egress IP dedup: 12
- GreyNoise reject: 0
- Timeouts: 1117 (ping=1112, xray_port=0, gemini=5, in-flight=0)
- Xray config errors: 83 | Ping conn errors: 2686
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 66 (Gemini: 66, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 635.37 ms
- Median P95: 809.68 ms
- Median jitter: 91.45 ms
- Mean probe success rate: 93.1%
- Mean Gemini quality score: 60.73

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2686 |
| PING_TIMEOUT | 1112 |
| GEMINI_BLOCKED | 427 |
| OTHER_COUNTRY | 224 |
| HIGH_JITTER | 93 |
| GEMINI_QFAIL | 92 |
| PASS_GEMINI | 90 |
| XRAY_CONFIG_ERROR | 83 |
| GEMINI_NET_ERR_35 | 10 |
| GEMINI_TIMEOUT | 5 |
| GEMINI_NET_ERR_56 | 3 |
| GEMINI_SUSTAIN_FAIL | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 25 |
| vless | reality | tcp | 443 | 20 |
| vless | reality | tcp | other | 7 |
| vless | tls | xhttp | 443 | 3 |
| vless | reality | xhttp | other | 3 |
| vless | reality | xhttp | 443 | 3 |
| vmess | tls | tcp | other | 2 |
| vless | reality | grpc | 443 | 1 |
| vless | reality | grpc | other | 1 |
| vless | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 82.18 | 196.85 | 196.85 | 204.54 | 7.68 | 100% |
| 2 | US | 81.74 | 176.71 | 176.71 | 193.91 | 17.2 | 100% |
| 3 | US | 78.95 | 172.74 | 172.74 | 211.18 | 38.44 | 100% |
| 4 | US | 78.88 | 138.06 | 138.06 | 198.13 | 60.06 | 100% |
| 5 | US | 77.71 | 206.19 | 206.19 | 238.42 | 32.24 | 100% |
| 6 | US | 74.92 | 207.63 | 207.63 | 263.3 | 55.67 | 100% |
| 7 | US | 74.10 | 264.48 | 264.48 | 300.05 | 35.57 | 100% |
| 8 | NL | 69.96 | 478.9 | 478.9 | 484.41 | 5.51 | 100% |
| 9 | US | 68.91 | 215.87 | 215.87 | 349.32 | 133.45 | 100% |
| 10 | DE | 68.89 | 507.56 | 507.56 | 513.82 | 6.26 | 100% |
| 11 | DE | 68.26 | 505.1 | 505.1 | 515.28 | 10.18 | 100% |
| 12 | US | 67.98 | 480.89 | 480.89 | 497.37 | 16.48 | 100% |
| 13 | DE | 67.43 | 495.61 | 495.61 | 512.58 | 16.96 | 100% |
| 14 | DE | 67.42 | 514.98 | 514.98 | 528.23 | 13.25 | 100% |
| 15 | FI | 67.12 | 541.94 | 541.94 | 552.21 | 10.27 | 100% |
| 16 | NL | 66.93 | 473.69 | 473.69 | 498.78 | 25.08 | 100% |
| 17 | NL | 66.90 | 507.01 | 507.01 | 525.05 | 18.04 | 100% |
| 18 | NL | 65.61 | 522.84 | 522.84 | 528.11 | 5.27 | 80% |
| 19 | DE | 65.58 | 547.44 | 547.44 | 566.18 | 18.75 | 100% |
| 20 | DE | 65.14 | 572.74 | 572.74 | 589.7 | 16.96 | 100% |
| 21 | NL | 64.59 | 464.34 | 464.34 | 511.38 | 47.04 | 100% |
| 22 | DE | 64.51 | 517.16 | 517.16 | 550.18 | 33.02 | 100% |
| 23 | FR | 64.46 | 445.71 | 445.71 | 500.32 | 54.61 | 100% |
| 24 | FI | 63.70 | 578.25 | 578.25 | 604.0 | 25.75 | 100% |
| 25 | TR | 63.47 | 661.85 | 661.85 | 674.85 | 13.0 | 100% |
| 26 | DE | 63.40 | 622.98 | 622.98 | 642.55 | 19.57 | 100% |
| 27 | DE | 62.81 | 615.84 | 615.84 | 640.79 | 24.95 | 100% |
| 28 | FI | 62.61 | 585.62 | 585.62 | 618.2 | 32.58 | 100% |
| 29 | US | 61.95 | 279.41 | 279.41 | 510.84 | 231.43 | 100% |
| 30 | DE | 61.67 | 612.42 | 612.42 | 646.89 | 34.48 | 100% |
| 31 | SG | 61.26 | 822.02 | 822.02 | 828.15 | 6.14 | 100% |
| 32 | CH | 60.81 | 859.25 | 859.25 | 864.09 | 4.83 | 100% |
| 33 | NL | 60.19 | 262.32 | 262.32 | 595.1 | 332.77 | 100% |
| 34 | DE | 59.99 | 256.68 | 256.68 | 612.16 | 355.47 | 100% |
| 35 | FR | 59.52 | 777.87 | 777.87 | 800.06 | 22.19 | 100% |
| 36 | DE | 59.15 | 516.25 | 516.25 | 610.63 | 94.38 | 100% |
| 37 | DE | 59.07 | 628.24 | 628.24 | 683.67 | 55.43 | 100% |
| 38 | SG | 58.87 | 859.32 | 859.32 | 875.46 | 16.14 | 100% |
| 39 | FR | 58.84 | 533.25 | 533.25 | 624.7 | 91.44 | 100% |
| 40 | DE | 57.46 | 646.28 | 646.28 | 715.53 | 69.25 | 100% |
| 41 | DE | 57.12 | 644.18 | 644.18 | 718.6 | 74.42 | 100% |
| 42 | DE | 56.91 | 486.74 | 486.74 | 643.56 | 156.82 | 100% |
| 43 | DE | 56.89 | 524.19 | 524.19 | 655.97 | 131.78 | 100% |
| 44 | SG | 56.64 | 979.72 | 979.72 | 997.42 | 17.7 | 100% |
| 45 | FI | 55.83 | 895.26 | 895.26 | 929.21 | 33.95 | 100% |
| 46 | DE | 55.41 | 570.51 | 570.51 | 707.08 | 136.57 | 100% |
| 47 | DE | 55.17 | 645.92 | 645.92 | 749.82 | 103.9 | 100% |
| 48 | FI | 54.97 | 597.52 | 597.52 | 728.41 | 130.89 | 100% |
| 49 | DE | 54.86 | 600.67 | 600.67 | 732.24 | 131.57 | 100% |
| 50 | NL | 54.62 | 483.0 | 483.0 | 713.24 | 230.24 | 100% |
| 51 | DE | 53.95 | 584.87 | 584.87 | 748.19 | 163.32 | 100% |
| 52 | DE | 53.58 | 630.29 | 630.29 | 774.75 | 144.46 | 100% |
| 53 | FI | 53.11 | 649.29 | 649.29 | 794.34 | 145.04 | 100% |
| 54 | DE | 52.74 | 581.39 | 581.39 | 783.73 | 202.34 | 100% |
| 55 | DE | 52.44 | 653.02 | 653.02 | 813.01 | 159.99 | 100% |
| 56 | DE | 51.68 | 814.04 | 814.04 | 917.83 | 103.79 | 100% |
| 57 | SG | 51.44 | 1256.65 | 1256.65 | 1285.99 | 29.35 | 100% |
| 58 | SG | 49.39 | 1384.39 | 1384.39 | 1419.8 | 35.41 | 100% |
| 59 | US | 48.66 | 507.85 | 507.85 | 1060.57 | 552.72 | 100% |
| 60 | US | 48.47 | 495.19 | 495.19 | 1099.47 | 604.28 | 100% |
| 61 | FR | 47.94 | 1266.22 | 1266.22 | 1329.82 | 63.6 | 100% |
| 62 | SG | 47.40 | 1166.54 | 1166.54 | 1254.16 | 87.62 | 100% |
| 63 | DE | 47.26 | 648.3 | 648.3 | 1046.39 | 398.1 | 100% |
| 64 | DE | 46.90 | 667.14 | 667.14 | 1063.15 | 396.01 | 100% |
| 65 | NL | 46.19 | 665.65 | 665.65 | 1119.21 | 453.56 | 100% |
| 66 | DE | 45.88 | 619.35 | 619.35 | 1192.14 | 572.8 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 187 | 82 | 41 | 12 | 8 | 9.8% | OK |
| miladtahanian/sub.txt | 172 | 120 | 24 | 11 | 2 | 1.7% | OK |
| R3ZARAHIMI/Original-Configs.txt | 138 | 54 | 17 | 1 | 1 | 1.9% | OK |
| roosterkid/V2RAY_RAW.txt | 50 | 8 | 5 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 150 | 61 | 6 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 81 | 22 | 8 | 2 | 2 | 9.1% | OK |
| Au1rxx/v2ray-base64.txt | 1437 | 143 | 82 | 3 | 2 | 1.4% | OK |
| 0xRadikal/configs.txt | 1022 | 152 | 97 | 14 | 7 | 4.6% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5718 | 460 | 14 | 4 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 87 | 3 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 278 | 155 | 15 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2351 | 422 | 42 | 2 | 1 | 0.2% | OK |
| Farid-Karimi/mixed_iran.txt | 491 | 88 | 18 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 75 | 52 | 8 | 4 | 5.3% | OK |
| barry-far/Sub4.txt | 432 | 125 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1326 | 415 | 54 | 4 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 814 | 175 | 67 | 17 | 1 | 0.6% | OK |
| mheidari98/vless | 8390 | 4132 | 307 | 103 | 37 | 0.9% | OK |
| mehrtat/vless.txt | 68 | 3 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt