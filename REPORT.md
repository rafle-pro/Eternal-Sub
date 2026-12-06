# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47690530846
- **Date UTC:** 2026-12-06 19:27
- **Duration:** 9.71 min
- **Runtime Budget:** 9.71 / 90.0 min (10.8%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=413, ws_non_443=1146
- TCP precheck: dropped=588 (reachable endpoints: 3041/3471 in 11.81s)
- Tested: 4814
- Alive: 439
- Allowed country: 291
- Iran alive: 0
- Gemini pass: 83
- Quality fail: 31 (dl=5, jitter=9, ka=16, up=1)
- Sustained fail: 3 (drop=3)
- Low score reject: 3
- Egress IP dedup: 12
- GreyNoise reject: 1
- Timeouts: 1434 (ping=1422, xray_port=0, gemini=12, in-flight=0)
- Xray config errors: 75 | Ping conn errors: 2811
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 33 (Gemini: 33, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 798.24 ms
- Median P95: 1041.13 ms
- Median jitter: 141.56 ms
- Mean probe success rate: 82.4%
- Mean Gemini quality score: 64.94

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2811 |
| PING_TIMEOUT | 1422 |
| GEMINI_BLOCKED | 191 |
| OTHER_COUNTRY | 148 |
| XRAY_CONFIG_ERROR | 75 |
| HIGH_JITTER | 67 |
| PASS_GEMINI | 49 |
| GEMINI_QFAIL | 31 |
| GEMINI_TIMEOUT | 12 |
| GEMINI_NET_ERR_56 | 3 |
| GEMINI_SUSTAIN_FAIL | 3 |
| GEMINI_NET_ERR_35 | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 67 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 7 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 13 |
| vless | reality | tcp | other | 4 |
| vless | tls | ws | 443 | 4 |
| vmess | tls | tcp | other | 3 |
| vless | tls | xhttp | 443 | 3 |
| vless | tls | xhttp | other | 2 |
| vless | reality | xhttp | other | 2 |
| vless | reality | grpc | 443 | 2 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.34 | 190.72 | 190.72 | 194.49 | 3.78 | 100% |
| 2 | US | 75.66 | 306.31 | 306.31 | 317.65 | 11.34 | 100% |
| 3 | NL | 73.62 | 364.94 | 364.94 | 373.31 | 8.37 | 100% |
| 4 | US | 73.39 | 283.57 | 283.57 | 317.19 | 33.62 | 100% |
| 5 | DE | 73.35 | 383.39 | 383.39 | 389.26 | 5.87 | 100% |
| 6 | DE | 73.16 | 271.86 | 271.86 | 312.08 | 40.22 | 100% |
| 7 | DE | 72.38 | 423.0 | 423.0 | 426.1 | 3.1 | 100% |
| 8 | NL | 71.88 | 442.67 | 442.67 | 444.75 | 2.08 | 100% |
| 9 | DE | 71.63 | 383.07 | 383.07 | 398.71 | 15.64 | 100% |
| 10 | NL | 71.62 | 410.62 | 410.62 | 420.11 | 9.49 | 100% |
| 11 | US | 71.57 | 129.56 | 129.56 | 318.63 | 189.07 | 100% |
| 12 | DE | 70.79 | 430.25 | 430.25 | 440.37 | 10.11 | 100% |
| 13 | DE | 70.45 | 447.97 | 447.97 | 456.45 | 8.48 | 100% |
| 14 | FR | 70.28 | 467.98 | 467.98 | 473.72 | 5.74 | 100% |
| 15 | GB | 70.00 | 354.16 | 354.16 | 389.55 | 35.39 | 100% |
| 16 | DE | 69.91 | 458.79 | 458.79 | 468.2 | 9.41 | 100% |
| 17 | FR | 69.77 | 433.55 | 433.55 | 448.93 | 15.38 | 100% |
| 18 | US | 68.56 | 405.27 | 405.27 | 436.07 | 30.8 | 100% |
| 19 | NL | 65.88 | 526.09 | 526.09 | 546.98 | 20.89 | 100% |
| 20 | FR | 63.73 | 341.09 | 341.09 | 461.03 | 119.94 | 100% |
| 21 | US | 63.38 | 431.37 | 431.37 | 504.17 | 72.8 | 100% |
| 22 | AU | 61.62 | 800.84 | 800.84 | 807.24 | 6.39 | 100% |
| 23 | SE | 60.25 | 250.62 | 250.62 | 606.61 | 355.99 | 100% |
| 24 | SG | 58.36 | 947.94 | 947.94 | 958.03 | 10.09 | 100% |
| 25 | SG | 57.48 | 961.05 | 961.05 | 975.16 | 14.11 | 100% |
| 26 | SG | 56.51 | 975.89 | 975.89 | 994.81 | 18.92 | 100% |
| 27 | SG | 56.39 | 944.92 | 944.92 | 968.12 | 23.21 | 100% |
| 28 | FI | 50.80 | 681.15 | 681.15 | 871.1 | 189.96 | 100% |
| 29 | US | 50.62 | 382.14 | 382.14 | 1102.25 | 720.11 | 100% |
| 30 | AE | 50.18 | 1353.67 | 1353.67 | 1384.93 | 31.26 | 100% |
| 31 | NL | 49.50 | 481.4 | 481.4 | 1019.81 | 538.41 | 100% |
| 32 | AE | 48.72 | 1341.15 | 1341.15 | 1386.99 | 45.84 | 100% |
| 33 | DE | 48.22 | 494.43 | 494.43 | 1127.33 | 632.9 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 163 | 72 | 31 | 5 | 3 | 4.2% | OK |
| miladtahanian/sub.txt | 149 | 110 | 9 | 6 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 127 | 66 | 9 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 28 | 6 | 1 | 1 | 1 | 16.7% | OK |
| MahanKenway/vless.txt | 129 | 54 | 2 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 71 | 27 | 23 | 6 | 4 | 14.8% | OK |
| Au1rxx/v2ray-base64.txt | 1477 | 136 | 51 | 6 | 4 | 2.9% | OK |
| 0xRadikal/configs.txt | 708 | 104 | 66 | 15 | 8 | 7.7% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5617 | 542 | 28 | 4 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 103 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 206 | 106 | 1 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2194 | 348 | 39 | 4 | 1 | 0.3% | OK |
| Farid-Karimi/mixed_iran.txt | 486 | 77 | 12 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 75 | 1 | 1 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1400 | 433 | 15 | 2 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 477 | 213 | 27 | 13 | 2 | 0.9% | OK |
| mheidari98/vless | 8866 | 4529 | 124 | 19 | 9 | 0.2% | OK |
| mehrtat/vless.txt | 29 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt