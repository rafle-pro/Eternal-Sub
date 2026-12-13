# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/49116189321
- **Date UTC:** 2026-12-13 13:45
- **Duration:** 10.04 min
- **Runtime Budget:** 10.04 / 90.0 min (11.2%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=405, ws_non_443=1182
- TCP precheck: dropped=704 (reachable endpoints: 3327/3694 in 11.52s)
- Tested: 5307
- Alive: 438
- Allowed country: 342
- Iran alive: 0
- Gemini pass: 78
- Quality fail: 25 (dl=10, jitter=11, ka=4)
- Sustained fail: 4 (drop=4)
- Low score reject: 4
- Egress IP dedup: 9
- GreyNoise reject: 1
- Timeouts: 1509 (ping=1494, xray_port=0, gemini=15, in-flight=0)
- Xray config errors: 81 | Ping conn errors: 3243
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 35 (Gemini: 35, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 655.16 ms
- Median P95: 962.06 ms
- Median jitter: 82.92 ms
- Mean probe success rate: 83.2%
- Mean Gemini quality score: 62.75

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3243 |
| PING_TIMEOUT | 1494 |
| GEMINI_BLOCKED | 244 |
| OTHER_COUNTRY | 96 |
| XRAY_CONFIG_ERROR | 81 |
| HIGH_JITTER | 51 |
| PASS_GEMINI | 49 |
| GEMINI_QFAIL | 25 |
| GEMINI_TIMEOUT | 15 |
| GEMINI_NET_ERR_35 | 5 |
| GEMINI_SUSTAIN_FAIL | 4 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 75 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 13 |
| vless | reality | tcp | other | 9 |
| vless | tls | ws | 443 | 4 |
| vless | reality | xhttp | other | 3 |
| vless | tls | xhttp | other | 2 |
| vmess | tls | tcp | other | 1 |
| vless | tls | tcp | other | 1 |
| vless | reality | xhttp | 443 | 1 |
| vless | tls | grpc | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.34 | 187.3 | 187.3 | 192.12 | 4.81 | 100% |
| 2 | US | 76.37 | 297.74 | 297.74 | 307.37 | 9.63 | 100% |
| 3 | NL | 75.62 | 287.85 | 287.85 | 304.6 | 16.75 | 100% |
| 4 | NL | 73.81 | 365.4 | 365.4 | 372.67 | 7.26 | 100% |
| 5 | DE | 71.88 | 401.44 | 401.44 | 411.42 | 9.98 | 100% |
| 6 | DE | 71.49 | 426.06 | 426.06 | 433.16 | 7.1 | 100% |
| 7 | US | 70.93 | 361.56 | 361.56 | 387.55 | 26.0 | 100% |
| 8 | DE | 70.25 | 415.26 | 415.26 | 431.79 | 16.54 | 100% |
| 9 | FR | 69.63 | 347.7 | 347.7 | 388.49 | 40.78 | 100% |
| 10 | NL | 69.32 | 432.29 | 432.29 | 450.82 | 18.52 | 100% |
| 11 | FI | 69.32 | 497.05 | 497.05 | 502.81 | 5.77 | 100% |
| 12 | US | 67.97 | 208.78 | 208.78 | 369.85 | 161.07 | 100% |
| 13 | FI | 67.77 | 474.24 | 474.24 | 493.43 | 19.2 | 100% |
| 14 | DE | 66.85 | 425.39 | 425.39 | 464.09 | 38.7 | 100% |
| 15 | US | 65.61 | 354.78 | 354.78 | 436.02 | 81.24 | 100% |
| 16 | FI | 65.30 | 464.85 | 464.85 | 505.26 | 40.41 | 100% |
| 17 | FI | 64.08 | 502.91 | 502.91 | 543.26 | 40.36 | 100% |
| 18 | FR | 62.35 | 347.52 | 347.52 | 489.97 | 142.44 | 100% |
| 19 | DE | 61.56 | 484.69 | 484.69 | 558.28 | 73.59 | 100% |
| 20 | CA | 61.06 | 197.12 | 197.12 | 652.3 | 455.18 | 100% |
| 21 | TR | 60.11 | 603.16 | 603.16 | 654.39 | 51.23 | 100% |
| 22 | US | 60.07 | 808.43 | 808.43 | 822.95 | 14.51 | 100% |
| 23 | NL | 59.12 | 464.63 | 464.63 | 587.51 | 122.88 | 100% |
| 24 | SG | 58.77 | 970.33 | 970.33 | 976.11 | 5.78 | 100% |
| 25 | FI | 58.26 | 537.18 | 537.18 | 636.22 | 99.04 | 100% |
| 26 | US | 55.62 | 445.79 | 445.79 | 681.02 | 235.23 | 100% |
| 27 | SG | 54.55 | 930.69 | 930.69 | 970.81 | 40.12 | 100% |
| 28 | NL | 54.43 | 851.3 | 851.3 | 906.27 | 54.98 | 100% |
| 29 | DE | 52.80 | 417.44 | 417.44 | 841.81 | 424.37 | 100% |
| 30 | GB | 52.54 | 566.61 | 566.61 | 789.19 | 222.58 | 100% |
| 31 | SG | 52.14 | 958.62 | 958.62 | 1019.48 | 60.85 | 100% |
| 32 | NL | 51.26 | 413.69 | 413.69 | 967.8 | 554.1 | 100% |
| 33 | SE | 49.92 | 1074.94 | 1074.94 | 1110.55 | 35.61 | 80% |
| 34 | SE | 46.18 | 1721.01 | 1721.01 | 1760.22 | 39.2 | 100% |
| 35 | SG | 45.95 | 1229.57 | 1229.57 | 1329.64 | 100.07 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 151 | 61 | 31 | 7 | 3 | 4.9% | OK |
| miladtahanian/sub.txt | 798 | 746 | 8 | 3 | 2 | 0.3% | OK |
| R3ZARAHIMI/Original-Configs.txt | 132 | 53 | 14 | 1 | 1 | 1.9% | OK |
| roosterkid/V2RAY_RAW.txt | 47 | 14 | 2 | 1 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 115 | 58 | 3 | 2 | 2 | 3.4% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 70 | 14 | 3 | 3 | 1 | 7.1% | OK |
| Au1rxx/v2ray-base64.txt | 1285 | 176 | 61 | 9 | 1 | 0.6% | OK |
| 0xRadikal/configs.txt | 766 | 111 | 74 | 14 | 5 | 4.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5998 | 530 | 17 | 7 | 4 | 0.8% | OK |
| F0rc3Run/proxies.txt | 96 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 178 | 94 | 1 | 1 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2337 | 339 | 22 | 2 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 730 | 135 | 33 | 2 | 1 | 0.7% | OK |
| liketolivefree/sub.txt | 65 | 47 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 40 | 7 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1502 | 485 | 4 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 553 | 228 | 22 | 5 | 2 | 0.9% | OK |
| mheidari98/vless | 9126 | 4435 | 143 | 21 | 13 | 0.3% | OK |
| mehrtat/vless.txt | 114 | 2 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt