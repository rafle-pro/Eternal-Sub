# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47129922317
- **Date UTC:** 2026-12-03 14:52
- **Duration:** 9.47 min
- **Runtime Budget:** 9.47 / 90.0 min (10.5%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=496, ws_non_443=683
- TCP precheck: dropped=871 (reachable endpoints: 2879/3457 in 13.19s)
- Tested: 4804
- Alive: 489
- Allowed country: 364
- Iran alive: 0
- Gemini pass: 83
- Quality fail: 34 (dl=6, jitter=10, ka=17, up=1)
- Sustained fail: 4 (drop=4)
- Low score reject: 5
- Egress IP dedup: 6
- GreyNoise reject: 2
- Timeouts: 1505 (ping=1495, xray_port=0, gemini=10, in-flight=0)
- Xray config errors: 82 | Ping conn errors: 2661
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 32 (Gemini: 32, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 579.63 ms
- Median P95: 821.04 ms
- Median jitter: 102.55 ms
- Mean probe success rate: 87.0%
- Mean Gemini quality score: 66.42

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2661 |
| PING_TIMEOUT | 1495 |
| GEMINI_BLOCKED | 265 |
| OTHER_COUNTRY | 125 |
| XRAY_CONFIG_ERROR | 82 |
| HIGH_JITTER | 77 |
| PASS_GEMINI | 45 |
| GEMINI_QFAIL | 34 |
| GEMINI_TIMEOUT | 10 |
| GEMINI_NET_ERR_35 | 5 |
| GEMINI_SUSTAIN_FAIL | 4 |
| GEMINI_NET_ERR_60 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 15 |
| vless | reality | tcp | other | 5 |
| vless | tls | xhttp | 443 | 3 |
| vless | reality | xhttp | other | 2 |
| vless | reality | grpc | other | 2 |
| vless | tls | tcp | 443 | 1 |
| vmess | tls | tcp | other | 1 |
| vless | tls | grpc | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.81 | 191.01 | 191.01 | 192.47 | 1.46 | 100% |
| 2 | US | 80.50 | 240.94 | 240.94 | 244.26 | 3.32 | 100% |
| 3 | US | 74.82 | 323.48 | 323.48 | 335.11 | 11.62 | 100% |
| 4 | NL | 73.63 | 364.46 | 364.46 | 372.88 | 8.42 | 100% |
| 5 | NL | 72.69 | 364.86 | 364.86 | 378.55 | 13.69 | 100% |
| 6 | GB | 72.14 | 378.07 | 378.07 | 391.84 | 13.77 | 100% |
| 7 | NL | 72.11 | 395.31 | 395.31 | 405.31 | 10.0 | 100% |
| 8 | US | 72.11 | 428.61 | 428.61 | 432.03 | 3.43 | 100% |
| 9 | US | 71.62 | 286.95 | 286.95 | 334.34 | 47.39 | 100% |
| 10 | DE | 70.62 | 413.08 | 413.08 | 427.83 | 14.75 | 100% |
| 11 | FI | 70.20 | 500.02 | 500.02 | 500.9 | 0.88 | 100% |
| 12 | NL | 69.75 | 428.7 | 428.7 | 445.29 | 16.59 | 100% |
| 13 | DE | 69.43 | 450.44 | 450.44 | 464.27 | 13.84 | 100% |
| 14 | DE | 69.21 | 478.73 | 478.73 | 488.34 | 9.61 | 100% |
| 15 | FR | 68.35 | 378.44 | 378.44 | 419.43 | 40.99 | 100% |
| 16 | FI | 68.29 | 484.54 | 484.54 | 498.32 | 13.79 | 100% |
| 17 | DE | 67.93 | 423.45 | 423.45 | 453.97 | 30.52 | 100% |
| 18 | DE | 66.90 | 452.87 | 452.87 | 483.37 | 30.5 | 100% |
| 19 | FI | 66.51 | 503.57 | 503.57 | 524.86 | 21.29 | 100% |
| 20 | NL | 65.61 | 468.1 | 468.1 | 504.9 | 36.8 | 100% |
| 21 | NL | 64.82 | 439.16 | 439.16 | 492.47 | 53.31 | 100% |
| 22 | DE | 64.73 | 204.03 | 204.03 | 466.2 | 262.17 | 100% |
| 23 | NL | 62.59 | 197.82 | 197.82 | 564.97 | 367.15 | 100% |
| 24 | FR | 61.55 | 351.8 | 351.8 | 508.57 | 156.77 | 100% |
| 25 | SG | 59.89 | 914.3 | 914.3 | 918.95 | 4.65 | 100% |
| 26 | SG | 59.05 | 928.05 | 928.05 | 936.01 | 7.96 | 100% |
| 27 | US | 57.81 | 384.46 | 384.46 | 614.41 | 229.95 | 100% |
| 28 | FI | 57.24 | 346.74 | 346.74 | 656.15 | 309.41 | 100% |
| 29 | DE | 56.91 | 489.87 | 489.87 | 644.45 | 154.58 | 100% |
| 30 | FI | 54.03 | 581.5 | 581.5 | 744.87 | 163.36 | 100% |
| 31 | FR | 50.80 | 607.84 | 607.84 | 760.02 | 152.18 | 80% |
| 32 | FR | 49.76 | 426.35 | 426.35 | 1093.26 | 666.91 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 175 | 96 | 30 | 2 | 1 | 1.0% | OK |
| miladtahanian/sub.txt | 172 | 121 | 10 | 8 | 1 | 0.8% | OK |
| R3ZARAHIMI/Original-Configs.txt | 116 | 43 | 6 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 25 | 5 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 143 | 63 | 6 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 62 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 53 | 12 | 7 | 1 | 1 | 8.3% | OK |
| Au1rxx/v2ray-base64.txt | 1468 | 158 | 92 | 5 | 3 | 1.9% | OK |
| 0xRadikal/configs.txt | 830 | 99 | 64 | 9 | 6 | 6.1% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5730 | 509 | 12 | 5 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 84 | 2 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 231 | 133 | 4 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2351 | 455 | 33 | 2 | 1 | 0.2% | OK |
| Farid-Karimi/mixed_iran.txt | 450 | 84 | 21 | 6 | 1 | 1.2% | OK |
| liketolivefree/sub.txt | 222 | 79 | 12 | 4 | 2 | 2.5% | OK |
| barry-far/Sub4.txt | 342 | 102 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1308 | 406 | 36 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 698 | 228 | 23 | 11 | 0 | 0.0% | OK |
| mheidari98/vless | 8390 | 4196 | 128 | 28 | 15 | 0.4% | OK |
| mehrtat/vless.txt | 51 | 1 | 1 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt