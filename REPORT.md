# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47525184700
- **Date UTC:** 2026-12-05 13:38
- **Duration:** 9.51 min
- **Runtime Budget:** 9.51 / 90.0 min (10.6%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=404, ws_non_443=850
- TCP precheck: dropped=497 (reachable endpoints: 3214/3557 in 11.37s)
- Tested: 5082
- Alive: 473
- Allowed country: 349
- Iran alive: 0
- Gemini pass: 78
- Quality fail: 32 (dl=5, jitter=6, ka=21)
- Sustained fail: 2 (drop=2)
- Low score reject: 4
- Egress IP dedup: 5
- GreyNoise reject: 0
- Timeouts: 1468 (ping=1458, xray_port=0, gemini=10, in-flight=0)
- Xray config errors: 83 | Ping conn errors: 3015
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 35 (Gemini: 35, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 631.55 ms
- Median P95: 840.55 ms
- Median jitter: 53.73 ms
- Mean probe success rate: 83.8%
- Mean Gemini quality score: 67.04

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3015 |
| PING_TIMEOUT | 1458 |
| GEMINI_BLOCKED | 250 |
| OTHER_COUNTRY | 124 |
| XRAY_CONFIG_ERROR | 83 |
| HIGH_JITTER | 53 |
| PASS_GEMINI | 44 |
| GEMINI_QFAIL | 32 |
| GEMINI_NET_ERR_35 | 10 |
| GEMINI_TIMEOUT | 10 |
| GEMINI_SUSTAIN_FAIL | 2 |
| GEMINI_NET_ERR_56 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 78 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 11 |
| vless | reality | tcp | other | 10 |
| vmess | tls | tcp | other | 2 |
| vless | reality | xhttp | other | 2 |
| vless | tls | xhttp | 443 | 2 |
| vless | tls | xhttp | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | reality | grpc | other | 2 |
| vless | tls | ws | 443 | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 82.26 | 189.42 | 189.42 | 199.13 | 9.71 | 100% |
| 2 | US | 79.09 | 267.47 | 267.47 | 270.82 | 3.35 | 100% |
| 3 | US | 75.50 | 258.45 | 258.45 | 285.72 | 27.28 | 100% |
| 4 | NL | 74.42 | 358.12 | 358.12 | 363.77 | 5.64 | 100% |
| 5 | GB | 74.21 | 344.9 | 344.9 | 354.67 | 9.78 | 100% |
| 6 | US | 73.57 | 348.3 | 348.3 | 360.9 | 12.6 | 100% |
| 7 | NL | 72.94 | 404.11 | 404.11 | 407.93 | 3.82 | 100% |
| 8 | GB | 72.86 | 371.64 | 371.64 | 382.75 | 11.11 | 100% |
| 9 | GB | 72.62 | 409.6 | 409.6 | 413.99 | 4.4 | 100% |
| 10 | FR | 71.86 | 406.66 | 406.66 | 415.64 | 8.99 | 100% |
| 11 | US | 71.29 | 457.98 | 457.98 | 460.3 | 2.32 | 100% |
| 12 | FR | 71.10 | 407.43 | 407.43 | 420.56 | 13.13 | 100% |
| 13 | DE | 70.58 | 445.87 | 445.87 | 454.05 | 8.18 | 100% |
| 14 | NL | 70.29 | 444.16 | 444.16 | 454.3 | 10.14 | 100% |
| 15 | DE | 70.04 | 290.69 | 290.69 | 352.15 | 61.45 | 100% |
| 16 | FR | 69.82 | 342.83 | 342.83 | 383.73 | 40.9 | 100% |
| 17 | DE | 68.19 | 455.21 | 455.21 | 475.87 | 20.65 | 100% |
| 18 | NL | 68.09 | 431.22 | 431.22 | 458.43 | 27.21 | 100% |
| 19 | NL | 67.35 | 456.59 | 456.59 | 482.75 | 26.16 | 100% |
| 20 | FR | 66.03 | 338.75 | 338.75 | 423.37 | 84.62 | 100% |
| 21 | FR | 65.69 | 450.51 | 450.51 | 491.72 | 41.21 | 100% |
| 22 | FI | 65.13 | 494.88 | 494.88 | 528.48 | 33.6 | 100% |
| 23 | US | 64.45 | 358.68 | 358.68 | 454.45 | 95.77 | 100% |
| 24 | DE | 64.37 | 577.3 | 577.3 | 598.47 | 21.17 | 100% |
| 25 | SE | 64.16 | 578.27 | 578.27 | 600.73 | 22.47 | 100% |
| 26 | NL | 62.67 | 596.04 | 596.04 | 625.94 | 29.91 | 100% |
| 27 | AU | 61.14 | 770.38 | 770.38 | 783.0 | 12.62 | 100% |
| 28 | GB | 61.11 | 668.82 | 668.82 | 696.7 | 27.88 | 100% |
| 29 | DE | 60.60 | 589.59 | 589.59 | 639.42 | 49.83 | 100% |
| 30 | FI | 59.43 | 653.07 | 653.07 | 698.65 | 45.58 | 100% |
| 31 | NL | 58.34 | 608.95 | 608.95 | 678.76 | 69.81 | 100% |
| 32 | NL | 58.16 | 644.04 | 644.04 | 705.46 | 61.42 | 100% |
| 33 | FI | 57.09 | 298.73 | 298.73 | 716.29 | 417.56 | 100% |
| 34 | FR | 51.19 | 391.06 | 391.06 | 1019.27 | 628.21 | 100% |
| 35 | NL | 50.89 | 409.65 | 409.65 | 1010.47 | 600.82 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 182 | 84 | 32 | 6 | 4 | 4.8% | OK |
| miladtahanian/sub.txt | 175 | 125 | 14 | 10 | 2 | 1.6% | OK |
| R3ZARAHIMI/Original-Configs.txt | 126 | 57 | 13 | 4 | 3 | 5.3% | OK |
| roosterkid/V2RAY_RAW.txt | 42 | 7 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 129 | 63 | 7 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 82 | 22 | 9 | 1 | 1 | 4.5% | OK |
| Au1rxx/v2ray-base64.txt | 1498 | 117 | 43 | 1 | 1 | 0.9% | OK |
| 0xRadikal/configs.txt | 759 | 99 | 65 | 16 | 9 | 9.1% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5737 | 523 | 15 | 3 | 2 | 0.4% | OK |
| F0rc3Run/proxies.txt | 87 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 211 | 96 | 5 | 1 | 1 | 1.0% | OK |
| ninjastrikers/all.txt | 2261 | 344 | 18 | 1 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 487 | 80 | 21 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 67 | 3 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 1 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1270 | 455 | 27 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 720 | 244 | 34 | 11 | 4 | 1.6% | OK |
| mheidari98/vless | 8636 | 4387 | 163 | 23 | 8 | 0.2% | OK |
| mehrtat/vless.txt | 44 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt