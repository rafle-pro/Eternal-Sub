# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50487369766
- **Date UTC:** 2026-12-19 12:37
- **Duration:** 8.72 min
- **Runtime Budget:** 8.72 / 90.0 min (9.7%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=358, ws_non_443=1026
- TCP precheck: dropped=386 (reachable endpoints: 2977/3284 in 12.3s)
- Tested: 4473
- Alive: 436
- Allowed country: 332
- Iran alive: 0
- Gemini pass: 74
- Quality fail: 20 (jitter=8, ka=11, up=1)
- Sustained fail: 3 (drop=3)
- Low score reject: 0
- Egress IP dedup: 6
- GreyNoise reject: 1
- Timeouts: 1285 (ping=1280, xray_port=0, gemini=5, in-flight=0)
- Xray config errors: 82 | Ping conn errors: 2643
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 44 (Gemini: 44, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 649.92 ms
- Median P95: 774.11 ms
- Median jitter: 31.95 ms
- Mean probe success rate: 83.8%
- Mean Gemini quality score: 65.41

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2643 |
| PING_TIMEOUT | 1280 |
| GEMINI_BLOCKED | 247 |
| OTHER_COUNTRY | 104 |
| XRAY_CONFIG_ERROR | 82 |
| PASS_GEMINI | 51 |
| HIGH_JITTER | 32 |
| GEMINI_QFAIL | 20 |
| GEMINI_NET_ERR_35 | 6 |
| GEMINI_TIMEOUT | 5 |
| GEMINI_SUSTAIN_FAIL | 3 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 79 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 17 |
| vmess | tls | tcp | other | 14 |
| vless | reality | tcp | other | 7 |
| vless | tls | ws | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |
| trojan | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | reality | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.90 | 192.75 | 192.75 | 193.29 | 0.54 | 100% |
| 2 | US | 78.18 | 189.61 | 189.61 | 225.8 | 36.19 | 100% |
| 3 | US | 77.29 | 190.4 | 190.4 | 233.54 | 43.14 | 100% |
| 4 | US | 73.95 | 189.1 | 189.1 | 267.77 | 78.68 | 100% |
| 5 | US | 71.29 | 232.5 | 232.5 | 313.8 | 81.3 | 100% |
| 6 | US | 70.05 | 329.48 | 329.48 | 373.42 | 43.94 | 100% |
| 7 | NL | 69.20 | 515.5 | 515.5 | 518.92 | 3.43 | 100% |
| 8 | US | 68.79 | 310.46 | 310.46 | 375.78 | 65.32 | 100% |
| 9 | DE | 68.71 | 512.48 | 512.48 | 518.91 | 6.43 | 100% |
| 10 | DE | 68.63 | 477.56 | 477.56 | 490.69 | 13.13 | 100% |
| 11 | DE | 68.60 | 513.32 | 513.32 | 520.21 | 6.89 | 100% |
| 12 | DE | 68.54 | 511.27 | 511.27 | 518.82 | 7.54 | 100% |
| 13 | US | 68.33 | 238.29 | 238.29 | 360.44 | 122.15 | 100% |
| 14 | NL | 67.73 | 509.96 | 509.96 | 522.29 | 12.33 | 100% |
| 15 | NL | 67.57 | 544.09 | 544.09 | 551.54 | 7.45 | 100% |
| 16 | NL | 67.40 | 508.14 | 508.14 | 522.81 | 14.67 | 100% |
| 17 | FR | 67.35 | 538.77 | 538.77 | 548.3 | 9.53 | 100% |
| 18 | FI | 67.16 | 587.63 | 587.63 | 590.75 | 3.12 | 100% |
| 19 | GB | 66.98 | 530.92 | 530.92 | 543.91 | 12.99 | 100% |
| 20 | US | 66.91 | 530.53 | 530.53 | 544.0 | 13.47 | 100% |
| 21 | FR | 66.60 | 488.91 | 488.91 | 512.79 | 23.88 | 100% |
| 22 | DE | 66.38 | 516.5 | 516.5 | 536.02 | 19.52 | 100% |
| 23 | TR | 66.12 | 608.9 | 608.9 | 614.49 | 5.59 | 100% |
| 24 | US | 66.07 | 471.29 | 471.29 | 503.47 | 32.18 | 100% |
| 25 | FI | 65.27 | 604.32 | 604.32 | 615.27 | 10.95 | 100% |
| 26 | DE | 64.80 | 513.14 | 513.14 | 544.86 | 31.72 | 100% |
| 27 | NO | 64.67 | 560.26 | 560.26 | 582.66 | 22.4 | 100% |
| 28 | SE | 64.51 | 593.99 | 593.99 | 611.24 | 17.25 | 100% |
| 29 | DE | 64.29 | 606.96 | 606.96 | 623.41 | 16.45 | 100% |
| 30 | FR | 64.09 | 523.84 | 523.84 | 558.64 | 34.79 | 100% |
| 31 | FR | 64.09 | 545.67 | 545.67 | 575.34 | 29.67 | 100% |
| 32 | GB | 64.01 | 659.01 | 659.01 | 669.25 | 10.24 | 100% |
| 33 | US | 63.68 | 490.49 | 490.49 | 538.14 | 47.65 | 100% |
| 34 | AU | 62.65 | 726.13 | 726.13 | 735.36 | 9.22 | 100% |
| 35 | DE | 62.50 | 722.46 | 722.46 | 733.0 | 10.54 | 100% |
| 36 | GB | 61.91 | 724.28 | 724.28 | 738.11 | 13.82 | 100% |
| 37 | NL | 59.24 | 957.17 | 957.17 | 961.55 | 4.38 | 100% |
| 38 | DE | 58.59 | 681.98 | 681.98 | 729.11 | 47.13 | 100% |
| 39 | US | 56.73 | 850.7 | 850.7 | 883.63 | 32.94 | 100% |
| 40 | DE | 56.19 | 755.37 | 755.37 | 811.1 | 55.73 | 100% |
| 41 | NL | 56.03 | 493.63 | 493.63 | 668.24 | 174.61 | 100% |
| 42 | FR | 55.09 | 555.5 | 555.5 | 709.01 | 153.51 | 100% |
| 43 | NL | 51.87 | 772.24 | 772.24 | 839.53 | 67.3 | 80% |
| 44 | SG | 46.04 | 1005.13 | 1005.13 | 1168.55 | 163.42 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 1605 | 482 | 162 | 31 | 21 | 4.4% | OK |
| miladtahanian/sub.txt | 164 | 85 | 10 | 1 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 140 | 40 | 11 | 1 | 1 | 2.5% | OK |
| roosterkid/V2RAY_RAW.txt | 34 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 126 | 61 | 3 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 445 | 15 | 7 | 1 | 1 | 6.7% | OK |
| Au1rxx/v2ray-base64.txt | 1617 | 21 | 5 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 1642 | 112 | 36 | 5 | 3 | 2.7% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7507 | 507 | 8 | 1 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 190 | 1 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 198 | 58 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2223 | 168 | 19 | 1 | 1 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 213 | 39 | 1 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 361 | 63 | 10 | 3 | 2 | 3.2% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1479 | 542 | 31 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 757 | 244 | 15 | 7 | 0 | 0.0% | OK |
| mheidari98/vless | 8091 | 3741 | 117 | 23 | 15 | 0.4% | OK |
| mehrtat/vless.txt | 57 | 1 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt