# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50063181460
- **Date UTC:** 2026-12-17 13:33
- **Duration:** 9.15 min
- **Runtime Budget:** 9.15 / 90.0 min (10.2%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=383, ws_non_443=1015
- TCP precheck: dropped=392 (reachable endpoints: 3084/3418 in 11.49s)
- Tested: 4672
- Alive: 392
- Allowed country: 301
- Iran alive: 0
- Gemini pass: 69
- Quality fail: 28 (dl=3, jitter=11, ka=12, up=2)
- Sustained fail: 3 (drop=3)
- Low score reject: 2
- Egress IP dedup: 2
- GreyNoise reject: 1
- Timeouts: 1414 (ping=1404, xray_port=0, gemini=10, in-flight=0)
- Xray config errors: 76 | Ping conn errors: 2720
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 33 (Gemini: 33, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 845.2 ms
- Median P95: 1172.61 ms
- Median jitter: 106.43 ms
- Mean probe success rate: 80.9%
- Mean Gemini quality score: 65.01

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2720 |
| PING_TIMEOUT | 1404 |
| GEMINI_BLOCKED | 214 |
| OTHER_COUNTRY | 91 |
| HIGH_JITTER | 80 |
| XRAY_CONFIG_ERROR | 76 |
| PASS_GEMINI | 38 |
| GEMINI_QFAIL | 28 |
| GEMINI_TIMEOUT | 10 |
| GEMINI_NET_ERR_35 | 8 |
| GEMINI_SUSTAIN_FAIL | 3 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 73 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 2 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 17 |
| vless | reality | tcp | other | 8 |
| vless | tls | ws | 443 | 2 |
| vless | tls | tcp | 443 | 2 |
| vless | reality | xhttp | other | 2 |
| vless | reality | xhttp | 443 | 1 |
| vmess | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.89 | 188.78 | 188.78 | 190.52 | 1.73 | 100% |
| 2 | US | 72.66 | 392.38 | 392.38 | 400.04 | 7.66 | 100% |
| 3 | US | 72.27 | 188.97 | 188.97 | 290.88 | 101.91 | 100% |
| 4 | US | 70.12 | 263.36 | 263.36 | 339.35 | 75.99 | 100% |
| 5 | GB | 69.77 | 464.54 | 464.54 | 473.65 | 9.11 | 100% |
| 6 | FR | 69.04 | 487.53 | 487.53 | 496.45 | 8.92 | 100% |
| 7 | DE | 69.03 | 500.48 | 500.48 | 507.18 | 6.71 | 100% |
| 8 | DE | 68.89 | 499.15 | 499.15 | 506.88 | 7.73 | 100% |
| 9 | NL | 68.47 | 487.76 | 487.76 | 499.91 | 12.15 | 100% |
| 10 | NL | 67.74 | 492.06 | 492.06 | 507.74 | 15.68 | 100% |
| 11 | DE | 67.68 | 494.12 | 494.12 | 509.75 | 15.63 | 100% |
| 12 | DE | 67.58 | 535.51 | 535.51 | 544.3 | 8.79 | 100% |
| 13 | DE | 67.50 | 525.67 | 525.67 | 536.53 | 10.86 | 100% |
| 14 | NL | 67.45 | 467.43 | 467.43 | 490.32 | 22.89 | 100% |
| 15 | DE | 67.10 | 530.72 | 530.72 | 543.05 | 12.33 | 100% |
| 16 | NL | 66.49 | 455.19 | 455.19 | 488.25 | 33.06 | 100% |
| 17 | FR | 65.52 | 476.54 | 476.54 | 511.73 | 35.2 | 100% |
| 18 | DE | 65.52 | 514.58 | 514.58 | 540.47 | 25.89 | 100% |
| 19 | FR | 65.26 | 485.41 | 485.41 | 520.41 | 35.0 | 100% |
| 20 | DE | 64.68 | 495.92 | 495.92 | 532.99 | 37.07 | 100% |
| 21 | NL | 63.71 | 482.83 | 482.83 | 532.66 | 49.83 | 100% |
| 22 | TR | 63.40 | 632.76 | 632.76 | 650.71 | 17.95 | 100% |
| 23 | GB | 62.73 | 603.93 | 603.93 | 631.81 | 27.88 | 100% |
| 24 | NL | 62.31 | 589.84 | 589.84 | 623.97 | 34.13 | 100% |
| 25 | NL | 61.25 | 547.82 | 547.82 | 602.79 | 54.97 | 100% |
| 26 | DE | 60.98 | 506.61 | 506.61 | 578.9 | 72.29 | 100% |
| 27 | GB | 59.60 | 695.6 | 695.6 | 730.69 | 35.09 | 100% |
| 28 | NL | 59.55 | 507.24 | 507.24 | 561.14 | 53.9 | 80% |
| 29 | US | 59.02 | 371.93 | 371.93 | 577.06 | 205.13 | 100% |
| 30 | DE | 57.62 | 774.34 | 774.34 | 812.12 | 37.78 | 100% |
| 31 | NL | 56.58 | 550.6 | 550.6 | 673.49 | 122.88 | 100% |
| 32 | NL | 56.41 | 578.3 | 578.3 | 690.17 | 111.87 | 100% |
| 33 | SG | 45.41 | 974.15 | 974.15 | 1172.61 | 198.47 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 338 | 141 | 20 | 2 | 2 | 1.4% | OK |
| miladtahanian/sub.txt | 192 | 87 | 21 | 1 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 126 | 38 | 11 | 2 | 2 | 5.3% | OK |
| roosterkid/V2RAY_RAW.txt | 63 | 1 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 130 | 61 | 3 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 64 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 196 | 22 | 8 | 1 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1581 | 49 | 22 | 2 | 1 | 2.0% | OK |
| 0xRadikal/configs.txt | 1123 | 113 | 59 | 6 | 4 | 3.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6648 | 521 | 15 | 3 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 176 | 2 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 211 | 43 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2283 | 313 | 18 | 5 | 3 | 1.0% | OK |
| Farid-Karimi/mixed_iran.txt | 643 | 82 | 15 | 1 | 1 | 1.2% | OK |
| liketolivefree/sub.txt | 270 | 99 | 3 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 41 | 8 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1371 | 441 | 5 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 678 | 289 | 25 | 10 | 3 | 1.0% | OK |
| mheidari98/vless | 8188 | 4088 | 166 | 35 | 17 | 0.4% | OK |
| mehrtat/vless.txt | 61 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt