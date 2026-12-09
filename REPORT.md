# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/48407681200
- **Date UTC:** 2026-12-09 21:29
- **Duration:** 10.23 min
- **Runtime Budget:** 10.23 / 90.0 min (11.4%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=397, ws_non_443=969
- TCP precheck: dropped=629 (reachable endpoints: 3348/3774 in 13.53s)
- Tested: 5118
- Alive: 569
- Allowed country: 388
- Iran alive: 0
- Gemini pass: 108
- Quality fail: 26 (dl=11, jitter=10, ka=5)
- Sustained fail: 6 (drop=6)
- Low score reject: 5
- Egress IP dedup: 19
- GreyNoise reject: 1
- Timeouts: 1540 (ping=1528, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 79 | Ping conn errors: 2854
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 51 (Gemini: 51, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 687.42 ms
- Median P95: 906.32 ms
- Median jitter: 131.98 ms
- Mean probe success rate: 87.8%
- Mean Gemini quality score: 66.65

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2854 |
| PING_TIMEOUT | 1528 |
| GEMINI_BLOCKED | 264 |
| OTHER_COUNTRY | 181 |
| HIGH_JITTER | 88 |
| XRAY_CONFIG_ERROR | 79 |
| PASS_GEMINI | 76 |
| GEMINI_QFAIL | 26 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_SUSTAIN_FAIL | 6 |
| GEMINI_NET_ERR_35 | 4 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 28 |
| vless | reality | tcp | other | 7 |
| vless | reality | xhttp | other | 5 |
| vless | reality | grpc | 443 | 4 |
| vmess | tls | tcp | other | 2 |
| vless | tls | ws | 443 | 2 |
| vless | reality | grpc | other | 1 |
| vless | tls | xhttp | 443 | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 92.24 | 69.34 | 69.34 | 73.42 | 4.08 | 100% |
| 2 | CA | 88.03 | 120.74 | 120.74 | 124.97 | 4.22 | 100% |
| 3 | US | 80.36 | 182.49 | 182.49 | 206.15 | 23.65 | 100% |
| 4 | US | 80.21 | 188.6 | 188.6 | 210.73 | 22.13 | 100% |
| 5 | US | 78.53 | 279.34 | 279.34 | 282.49 | 3.15 | 100% |
| 6 | US | 76.95 | 292.77 | 292.77 | 300.61 | 7.83 | 100% |
| 7 | US | 76.91 | 294.58 | 294.58 | 302.15 | 7.57 | 100% |
| 8 | US | 75.94 | 315.19 | 315.19 | 322.76 | 7.57 | 100% |
| 9 | DE | 74.31 | 379.88 | 379.88 | 381.66 | 1.78 | 100% |
| 10 | NL | 73.99 | 362.77 | 362.77 | 369.69 | 6.92 | 100% |
| 11 | US | 73.68 | 91.73 | 91.73 | 294.4 | 202.67 | 100% |
| 12 | DE | 73.30 | 397.48 | 397.48 | 400.81 | 3.33 | 100% |
| 13 | US | 72.98 | 309.98 | 309.98 | 337.37 | 27.38 | 100% |
| 14 | DE | 72.04 | 408.89 | 408.89 | 416.43 | 7.54 | 100% |
| 15 | DE | 71.89 | 413.41 | 413.41 | 420.84 | 7.43 | 100% |
| 16 | NL | 71.68 | 396.71 | 396.71 | 408.89 | 12.18 | 100% |
| 17 | DE | 71.26 | 402.7 | 402.7 | 416.0 | 13.3 | 100% |
| 18 | FI | 70.93 | 457.5 | 457.5 | 461.74 | 4.24 | 100% |
| 19 | DE | 70.56 | 444.03 | 444.03 | 452.7 | 8.66 | 100% |
| 20 | NL | 69.97 | 444.31 | 444.31 | 456.22 | 11.91 | 100% |
| 21 | US | 69.12 | 429.74 | 429.74 | 450.16 | 20.42 | 100% |
| 22 | NL | 69.08 | 417.16 | 417.16 | 440.94 | 23.78 | 100% |
| 23 | FI | 68.95 | 488.7 | 488.7 | 497.93 | 9.23 | 100% |
| 24 | FI | 68.77 | 496.58 | 496.58 | 505.37 | 8.79 | 100% |
| 25 | SE | 68.74 | 456.62 | 456.62 | 473.41 | 16.79 | 100% |
| 26 | FR | 68.45 | 344.82 | 344.82 | 397.79 | 52.97 | 100% |
| 27 | NL | 68.40 | 432.94 | 432.94 | 457.46 | 24.52 | 100% |
| 28 | NL | 68.36 | 440.06 | 440.06 | 463.14 | 23.08 | 100% |
| 29 | FR | 66.93 | 374.32 | 374.32 | 430.59 | 56.27 | 100% |
| 30 | SE | 64.28 | 503.64 | 503.64 | 542.07 | 38.43 | 100% |
| 31 | NL | 64.07 | 218.0 | 218.0 | 477.81 | 259.82 | 100% |
| 32 | US | 62.42 | 621.13 | 621.13 | 647.96 | 26.83 | 100% |
| 33 | TR | 62.28 | 630.58 | 630.58 | 656.71 | 26.13 | 100% |
| 34 | DE | 61.90 | 526.25 | 526.25 | 580.96 | 54.71 | 100% |
| 35 | SE | 60.91 | 895.46 | 895.46 | 896.53 | 1.07 | 100% |
| 36 | US | 60.40 | 463.48 | 463.48 | 563.93 | 100.45 | 100% |
| 37 | DE | 60.19 | 218.46 | 218.46 | 662.31 | 443.85 | 100% |
| 38 | SG | 60.06 | 932.86 | 932.86 | 935.02 | 2.17 | 100% |
| 39 | SG | 58.66 | 926.35 | 926.35 | 936.69 | 10.34 | 100% |
| 40 | US | 58.04 | 834.52 | 834.52 | 859.5 | 24.97 | 100% |
| 41 | NL | 56.84 | 645.06 | 645.06 | 722.95 | 77.89 | 100% |
| 42 | NL | 56.67 | 984.48 | 984.48 | 1001.44 | 16.96 | 100% |
| 43 | FI | 55.86 | 469.06 | 469.06 | 671.11 | 202.05 | 100% |
| 44 | NL | 55.66 | 596.58 | 596.58 | 713.72 | 117.13 | 100% |
| 45 | SG | 55.03 | 935.26 | 935.26 | 970.38 | 35.12 | 100% |
| 46 | US | 54.54 | 952.49 | 952.49 | 989.49 | 37.0 | 100% |
| 47 | CH | 54.31 | 778.09 | 778.09 | 851.3 | 73.21 | 100% |
| 48 | NL | 54.09 | 687.42 | 687.42 | 793.59 | 106.17 | 100% |
| 49 | DE | 53.62 | 355.66 | 355.66 | 868.52 | 512.86 | 100% |
| 50 | SG | 48.77 | 1124.68 | 1124.68 | 1199.25 | 74.57 | 100% |
| 51 | DE | 47.87 | 847.56 | 847.56 | 1029.32 | 181.75 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 154 | 75 | 45 | 12 | 5 | 6.7% | OK |
| miladtahanian/sub.txt | 242 | 193 | 18 | 7 | 1 | 0.5% | OK |
| R3ZARAHIMI/Original-Configs.txt | 145 | 46 | 15 | 1 | 1 | 2.2% | OK |
| roosterkid/V2RAY_RAW.txt | 32 | 8 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 133 | 64 | 6 | 2 | 1 | 1.6% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 57 | 14 | 7 | 2 | 2 | 14.3% | OK |
| Au1rxx/v2ray-base64.txt | 1430 | 127 | 57 | 10 | 7 | 5.5% | OK |
| 0xRadikal/configs.txt | 842 | 106 | 66 | 13 | 7 | 6.6% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5923 | 529 | 14 | 2 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 91 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 211 | 91 | 2 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2281 | 359 | 32 | 2 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 749 | 104 | 19 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 119 | 58 | 2 | 1 | 1 | 1.7% | OK |
| barry-far/Sub4.txt | 44 | 12 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1418 | 510 | 8 | 1 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 719 | 249 | 22 | 7 | 1 | 0.4% | OK |
| mheidari98/vless | 8963 | 4505 | 253 | 48 | 24 | 0.5% | OK |
| mehrtat/vless.txt | 52 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt