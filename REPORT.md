# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/49240311869
- **Date UTC:** 2026-12-14 08:12
- **Duration:** 10.34 min
- **Runtime Budget:** 10.34 / 90.0 min (11.5%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=386, ws_non_443=1122
- TCP precheck: dropped=717 (reachable endpoints: 3254/3648 in 11.55s)
- Tested: 5333
- Alive: 477
- Allowed country: 356
- Iran alive: 0
- Gemini pass: 97
- Quality fail: 32 (dl=3, jitter=17, ka=10, up=2)
- Sustained fail: 2 (drop=2)
- Low score reject: 7
- Egress IP dedup: 5
- GreyNoise reject: 1
- Timeouts: 1517 (ping=1502, xray_port=0, gemini=15, in-flight=0)
- Xray config errors: 80 | Ping conn errors: 3214
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 50 (Gemini: 50, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 654.54 ms
- Median P95: 808.5 ms
- Median jitter: 51.95 ms
- Mean probe success rate: 85.4%
- Mean Gemini quality score: 65.81

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3214 |
| PING_TIMEOUT | 1502 |
| GEMINI_BLOCKED | 241 |
| OTHER_COUNTRY | 121 |
| XRAY_CONFIG_ERROR | 80 |
| PASS_GEMINI | 63 |
| HIGH_JITTER | 60 |
| GEMINI_QFAIL | 32 |
| GEMINI_TIMEOUT | 15 |
| GEMINI_NET_ERR_35 | 3 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 72 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 8 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 19 |
| vless | reality | tcp | other | 11 |
| vless | tls | ws | 443 | 7 |
| vless | reality | xhttp | other | 4 |
| vless | reality | xhttp | 443 | 2 |
| vless | tls | grpc | 443 | 2 |
| vless | reality | grpc | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| trojan | tls | tcp | 443 | 1 |
| vless | tls | grpc | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 92.78 | 65.68 | 65.68 | 68.74 | 3.06 | 100% |
| 2 | US | 89.67 | 86.86 | 86.86 | 96.3 | 9.44 | 100% |
| 3 | US | 88.42 | 117.88 | 117.88 | 121.27 | 3.39 | 100% |
| 4 | US | 82.11 | 217.67 | 217.67 | 219.59 | 1.92 | 100% |
| 5 | US | 78.38 | 246.91 | 246.91 | 259.71 | 12.8 | 100% |
| 6 | US | 76.55 | 190.2 | 190.2 | 240.06 | 49.87 | 100% |
| 7 | US | 75.14 | 258.91 | 258.91 | 288.68 | 29.77 | 100% |
| 8 | US | 74.74 | 199.12 | 199.12 | 261.77 | 62.65 | 100% |
| 9 | US | 73.04 | 95.34 | 95.34 | 308.05 | 212.71 | 100% |
| 10 | NL | 72.28 | 420.4 | 420.4 | 424.48 | 4.08 | 100% |
| 11 | NL | 71.69 | 402.37 | 402.37 | 413.24 | 10.88 | 100% |
| 12 | NL | 71.09 | 418.76 | 418.76 | 429.55 | 10.79 | 100% |
| 13 | NL | 70.66 | 445.28 | 445.28 | 453.15 | 7.87 | 100% |
| 14 | US | 70.49 | 272.23 | 272.23 | 338.5 | 66.27 | 100% |
| 15 | GB | 69.98 | 401.6 | 401.6 | 405.71 | 4.11 | 80% |
| 16 | DE | 69.23 | 515.85 | 515.85 | 519.04 | 3.19 | 100% |
| 17 | DE | 69.20 | 486.78 | 486.78 | 494.98 | 8.2 | 100% |
| 18 | GB | 69.10 | 466.47 | 466.47 | 479.01 | 12.54 | 100% |
| 19 | DE | 69.05 | 491.23 | 491.23 | 499.45 | 8.22 | 100% |
| 20 | DE | 68.72 | 447.05 | 447.05 | 466.09 | 19.04 | 100% |
| 21 | FI | 68.62 | 511.51 | 511.51 | 518.58 | 7.07 | 100% |
| 22 | DE | 67.77 | 468.42 | 468.42 | 488.87 | 20.45 | 100% |
| 23 | SE | 66.41 | 565.12 | 565.12 | 575.65 | 10.53 | 100% |
| 24 | DE | 66.32 | 472.41 | 472.41 | 502.35 | 29.93 | 100% |
| 25 | FR | 65.63 | 545.33 | 545.33 | 564.15 | 18.82 | 100% |
| 26 | FI | 65.05 | 518.05 | 518.05 | 546.67 | 28.62 | 100% |
| 27 | NL | 65.00 | 438.49 | 438.49 | 490.19 | 51.7 | 100% |
| 28 | DE | 64.98 | 538.82 | 538.82 | 563.35 | 24.53 | 100% |
| 29 | FR | 64.92 | 453.25 | 453.25 | 500.74 | 47.5 | 100% |
| 30 | GB | 64.73 | 592.3 | 592.3 | 608.45 | 16.15 | 100% |
| 31 | US | 62.88 | 311.61 | 311.61 | 476.12 | 164.52 | 100% |
| 32 | DE | 62.62 | 487.02 | 487.02 | 546.89 | 59.87 | 100% |
| 33 | FR | 62.13 | 462.81 | 462.81 | 538.04 | 75.23 | 100% |
| 34 | FR | 61.48 | 415.51 | 415.51 | 525.04 | 109.53 | 100% |
| 35 | DE | 61.40 | 537.65 | 537.65 | 594.14 | 56.48 | 100% |
| 36 | FR | 61.31 | 257.93 | 257.93 | 549.91 | 291.99 | 100% |
| 37 | SG | 61.09 | 844.28 | 844.28 | 849.08 | 4.8 | 100% |
| 38 | GB | 60.68 | 660.37 | 660.37 | 693.26 | 32.89 | 100% |
| 39 | DE | 58.77 | 290.13 | 290.13 | 633.64 | 343.51 | 100% |
| 40 | FI | 58.33 | 563.5 | 563.5 | 649.96 | 86.46 | 100% |
| 41 | NL | 56.66 | 649.3 | 649.3 | 728.3 | 79.0 | 100% |
| 42 | DE | 56.26 | 262.51 | 262.51 | 850.28 | 587.77 | 100% |
| 43 | SG | 56.13 | 996.41 | 996.41 | 1015.84 | 19.43 | 100% |
| 44 | NL | 55.32 | 917.14 | 917.14 | 952.35 | 35.21 | 100% |
| 45 | NL | 54.12 | 796.32 | 796.32 | 867.25 | 70.93 | 100% |
| 46 | SG | 51.17 | 975.78 | 975.78 | 1045.51 | 69.72 | 100% |
| 47 | SG | 50.51 | 1319.49 | 1319.49 | 1350.93 | 31.44 | 100% |
| 48 | NL | 46.59 | 538.49 | 538.49 | 1235.34 | 696.86 | 100% |
| 49 | US | 46.29 | 710.23 | 710.23 | 1089.22 | 378.99 | 100% |
| 50 | DE | 45.03 | 875.59 | 875.59 | 1155.6 | 280.0 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 396 | 168 | 86 | 14 | 8 | 4.8% | OK |
| miladtahanian/sub.txt | 787 | 727 | 6 | 3 | 3 | 0.4% | OK |
| R3ZARAHIMI/Original-Configs.txt | 124 | 54 | 17 | 4 | 3 | 5.6% | OK |
| roosterkid/V2RAY_RAW.txt | 34 | 8 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 135 | 58 | 4 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 58 | 10 | 2 | 1 | 1 | 10.0% | OK |
| Au1rxx/v2ray-base64.txt | 1350 | 171 | 76 | 14 | 6 | 3.5% | OK |
| 0xRadikal/configs.txt | 732 | 88 | 42 | 6 | 3 | 3.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6014 | 535 | 11 | 4 | 3 | 0.6% | OK |
| F0rc3Run/proxies.txt | 74 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 190 | 104 | 2 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2302 | 354 | 31 | 3 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 604 | 94 | 20 | 3 | 1 | 1.1% | OK |
| liketolivefree/sub.txt | 65 | 47 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 3 | 2 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1611 | 548 | 47 | 3 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1403 | 612 | 25 | 14 | 3 | 0.5% | OK |
| mheidari98/vless | 8625 | 3915 | 105 | 28 | 19 | 0.5% | OK |
| mehrtat/vless.txt | 32 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt