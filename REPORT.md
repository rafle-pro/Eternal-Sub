# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/48938940786
- **Date UTC:** 2026-12-12 06:07
- **Duration:** 10.29 min
- **Runtime Budget:** 10.29 / 90.0 min (11.4%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=354, ws_non_443=1049
- TCP precheck: dropped=748 (reachable endpoints: 3141/3591 in 11.63s)
- Tested: 5000
- Alive: 498
- Allowed country: 399
- Iran alive: 0
- Gemini pass: 151
- Quality fail: 51 (dl=4, jitter=10, ka=33, up=4)
- Sustained fail: 2 (drop=2)
- Low score reject: 4
- Egress IP dedup: 17
- GreyNoise reject: 0
- Timeouts: 1421 (ping=1410, xray_port=0, gemini=11, in-flight=0)
- Xray config errors: 87 | Ping conn errors: 2961
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 77 (Gemini: 77, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 677.39 ms
- Median P95: 857.06 ms
- Median jitter: 67.47 ms
- Mean probe success rate: 84.2%
- Mean Gemini quality score: 64.9

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2961 |
| PING_TIMEOUT | 1410 |
| GEMINI_BLOCKED | 231 |
| OTHER_COUNTRY | 99 |
| PASS_GEMINI | 98 |
| XRAY_CONFIG_ERROR | 87 |
| GEMINI_QFAIL | 51 |
| HIGH_JITTER | 44 |
| GEMINI_TIMEOUT | 11 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 84 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 26 |
| vless | tls | ws | 443 | 21 |
| vless | reality | tcp | other | 14 |
| vless | reality | xhttp | other | 5 |
| vmess | tls | tcp | other | 3 |
| vless | reality | xhttp | 443 | 1 |
| vless | reality | grpc | 443 | 1 |
| vless | tls | tcp | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | reality | grpc | other | 1 |
| vless | tls | xhttp | 443 | 1 |
| vless | tls | grpc | 443 | 1 |
| vless | tls | grpc | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 85.67 | 142.99 | 142.99 | 150.91 | 7.92 | 100% |
| 2 | US | 83.21 | 185.92 | 185.92 | 191.84 | 5.91 | 100% |
| 3 | US | 82.19 | 190.4 | 190.4 | 200.15 | 9.75 | 100% |
| 4 | US | 81.84 | 203.58 | 203.58 | 210.91 | 7.33 | 100% |
| 5 | US | 81.11 | 198.46 | 198.46 | 211.45 | 13.0 | 100% |
| 6 | US | 80.61 | 221.53 | 221.53 | 229.82 | 8.29 | 100% |
| 7 | US | 79.95 | 187.49 | 187.49 | 211.79 | 24.3 | 100% |
| 8 | US | 79.66 | 236.84 | 236.84 | 245.62 | 8.78 | 100% |
| 9 | CA | 78.32 | 244.99 | 244.99 | 258.72 | 13.74 | 100% |
| 10 | US | 77.79 | 132.13 | 132.13 | 208.71 | 76.57 | 100% |
| 11 | US | 77.79 | 192.54 | 192.54 | 230.46 | 37.92 | 100% |
| 12 | US | 76.40 | 99.03 | 99.03 | 231.15 | 132.12 | 100% |
| 13 | US | 74.48 | 232.52 | 232.52 | 279.14 | 46.62 | 100% |
| 14 | US | 72.53 | 178.79 | 178.79 | 286.03 | 107.25 | 100% |
| 15 | US | 70.77 | 232.66 | 232.66 | 320.89 | 88.23 | 100% |
| 16 | DE | 69.27 | 496.49 | 496.49 | 502.63 | 6.14 | 100% |
| 17 | DE | 69.26 | 513.59 | 513.59 | 516.98 | 3.39 | 100% |
| 18 | NL | 69.18 | 473.52 | 473.52 | 484.27 | 10.74 | 100% |
| 19 | NL | 69.18 | 479.96 | 479.96 | 489.51 | 9.55 | 100% |
| 20 | DE | 68.95 | 525.59 | 525.59 | 528.69 | 3.1 | 100% |
| 21 | GB | 68.45 | 479.98 | 479.98 | 493.75 | 13.77 | 100% |
| 22 | FI | 68.20 | 531.43 | 531.43 | 537.49 | 6.06 | 100% |
| 23 | US | 68.05 | 75.69 | 75.69 | 549.14 | 473.44 | 100% |
| 24 | DE | 67.76 | 488.7 | 488.7 | 504.96 | 16.26 | 100% |
| 25 | NL | 67.66 | 517.77 | 517.77 | 529.11 | 11.34 | 100% |
| 26 | NL | 67.60 | 519.86 | 519.86 | 531.16 | 11.3 | 100% |
| 27 | US | 67.33 | 213.17 | 213.17 | 383.79 | 170.62 | 100% |
| 28 | NL | 67.32 | 521.68 | 521.68 | 534.34 | 12.66 | 100% |
| 29 | DE | 66.63 | 530.58 | 530.58 | 545.8 | 15.21 | 100% |
| 30 | FR | 66.61 | 481.8 | 481.8 | 507.3 | 25.5 | 100% |
| 31 | DE | 66.57 | 598.98 | 598.98 | 603.58 | 4.6 | 100% |
| 32 | FR | 66.38 | 468.94 | 468.94 | 499.26 | 30.32 | 100% |
| 33 | DE | 66.19 | 521.68 | 521.68 | 541.38 | 19.7 | 100% |
| 34 | FI | 66.16 | 579.46 | 579.46 | 589.16 | 9.7 | 100% |
| 35 | NL | 65.97 | 517.33 | 517.33 | 539.44 | 22.11 | 100% |
| 36 | DE | 65.85 | 510.55 | 510.55 | 534.94 | 24.39 | 100% |
| 37 | DE | 64.74 | 582.47 | 582.47 | 600.22 | 17.76 | 100% |
| 38 | US | 64.58 | 270.42 | 270.42 | 438.32 | 167.9 | 100% |
| 39 | FI | 63.92 | 566.45 | 566.45 | 592.94 | 26.49 | 100% |
| 40 | DE | 63.85 | 591.4 | 591.4 | 613.53 | 22.13 | 100% |
| 41 | FI | 63.70 | 606.32 | 606.32 | 626.74 | 20.42 | 100% |
| 42 | DE | 63.60 | 524.22 | 524.22 | 563.11 | 38.89 | 100% |
| 43 | DE | 63.40 | 605.38 | 605.38 | 628.03 | 22.66 | 100% |
| 44 | DE | 63.23 | 548.87 | 548.87 | 584.72 | 35.84 | 100% |
| 45 | DE | 62.06 | 599.39 | 599.39 | 633.5 | 34.1 | 100% |
| 46 | FI | 61.87 | 658.47 | 658.47 | 682.55 | 24.08 | 100% |
| 47 | SG | 61.74 | 838.52 | 838.52 | 840.53 | 2.0 | 100% |
| 48 | DE | 61.51 | 544.57 | 544.57 | 597.76 | 53.19 | 100% |
| 49 | DE | 61.50 | 554.94 | 554.94 | 605.18 | 50.24 | 100% |
| 50 | FR | 61.41 | 558.23 | 558.23 | 608.49 | 50.26 | 100% |
| 51 | SG | 61.32 | 808.52 | 808.52 | 815.72 | 7.2 | 100% |
| 52 | DE | 60.98 | 601.77 | 601.77 | 644.77 | 43.0 | 100% |
| 53 | DE | 60.72 | 549.27 | 549.27 | 609.66 | 60.39 | 100% |
| 54 | US | 60.42 | 475.37 | 475.37 | 569.4 | 94.03 | 100% |
| 55 | DE | 59.93 | 547.21 | 547.21 | 617.78 | 70.57 | 100% |
| 56 | DE | 59.42 | 678.99 | 678.99 | 718.99 | 40.0 | 100% |
| 57 | SG | 59.28 | 862.4 | 862.4 | 875.64 | 13.24 | 100% |
| 58 | SE | 58.86 | 589.52 | 589.52 | 659.04 | 69.52 | 100% |
| 59 | SG | 58.41 | 837.24 | 837.24 | 859.22 | 21.98 | 100% |
| 60 | FR | 58.17 | 295.69 | 295.69 | 658.71 | 363.02 | 100% |
| 61 | SE | 57.86 | 1038.06 | 1038.06 | 1043.29 | 5.23 | 100% |
| 62 | DE | 57.38 | 653.28 | 653.28 | 721.41 | 68.12 | 100% |
| 63 | DE | 57.34 | 610.44 | 610.44 | 693.39 | 82.95 | 100% |
| 64 | DE | 57.30 | 525.31 | 525.31 | 647.96 | 122.65 | 100% |
| 65 | FR | 57.16 | 475.88 | 475.88 | 634.88 | 158.99 | 100% |
| 66 | SG | 57.15 | 867.81 | 867.81 | 894.96 | 27.15 | 100% |
| 67 | US | 56.45 | 373.85 | 373.85 | 674.35 | 300.5 | 100% |
| 68 | NL | 56.00 | 952.2 | 952.2 | 977.39 | 25.18 | 100% |
| 69 | DE | 55.31 | 517.71 | 517.71 | 693.13 | 175.42 | 100% |
| 70 | DE | 55.13 | 568.9 | 568.9 | 712.83 | 143.93 | 100% |
| 71 | NL | 54.97 | 671.85 | 671.85 | 768.89 | 97.03 | 100% |
| 72 | DE | 54.14 | 841.89 | 841.89 | 902.09 | 60.19 | 100% |
| 73 | NL | 49.97 | 1020.22 | 1020.22 | 1097.57 | 77.35 | 100% |
| 74 | SG | 49.29 | 871.79 | 871.79 | 1003.75 | 131.96 | 100% |
| 75 | SG | 47.90 | 1240.99 | 1240.99 | 1308.66 | 67.67 | 100% |
| 76 | GB | 47.23 | 715.04 | 715.04 | 900.36 | 185.31 | 80% |
| 77 | DE | 46.89 | 611.02 | 611.02 | 1102.86 | 491.84 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 148 | 70 | 44 | 13 | 6 | 8.6% | OK |
| miladtahanian/sub.txt | 661 | 597 | 20 | 8 | 4 | 0.7% | OK |
| R3ZARAHIMI/Original-Configs.txt | 137 | 51 | 13 | 3 | 1 | 2.0% | OK |
| roosterkid/V2RAY_RAW.txt | 53 | 11 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 123 | 60 | 5 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 127 | 54 | 15 | 1 | 1 | 1.9% | OK |
| Au1rxx/v2ray-base64.txt | 1152 | 235 | 98 | 22 | 10 | 4.3% | OK |
| 0xRadikal/configs.txt | 839 | 75 | 49 | 11 | 7 | 9.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5849 | 534 | 30 | 14 | 4 | 0.7% | OK |
| F0rc3Run/proxies.txt | 93 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 47 | 31 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2298 | 396 | 21 | 2 | 1 | 0.3% | OK |
| Farid-Karimi/mixed_iran.txt | 607 | 86 | 15 | 3 | 2 | 2.3% | OK |
| liketolivefree/sub.txt | 65 | 46 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1653 | 593 | 6 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1063 | 307 | 50 | 35 | 15 | 4.9% | OK |
| mheidari98/vless | 8419 | 3942 | 128 | 38 | 26 | 0.7% | OK |
| mehrtat/vless.txt | 31 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt