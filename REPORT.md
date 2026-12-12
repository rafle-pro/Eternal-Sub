# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/49034335758
- **Date UTC:** 2026-12-12 22:36
- **Duration:** 9.5 min
- **Runtime Budget:** 9.5 / 90.0 min (10.6%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=382, ws_non_443=1084
- TCP precheck: dropped=834 (reachable endpoints: 3260/3667 in 11.24s)
- Tested: 4975
- Alive: 456
- Allowed country: 312
- Iran alive: 0
- Gemini pass: 91
- Quality fail: 17 (dl=4, jitter=9, ka=2, up=2)
- Sustained fail: 6 (drop=6)
- Low score reject: 7
- Egress IP dedup: 16
- GreyNoise reject: 1
- Timeouts: 1296 (ping=1283, xray_port=0, gemini=13, in-flight=0)
- Xray config errors: 83 | Ping conn errors: 3074
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 44 (Gemini: 44, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 693.56 ms
- Median P95: 936.28 ms
- Median jitter: 100.06 ms
- Mean probe success rate: 83.8%
- Mean Gemini quality score: 64.15

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3074 |
| PING_TIMEOUT | 1283 |
| GEMINI_BLOCKED | 203 |
| OTHER_COUNTRY | 144 |
| XRAY_CONFIG_ERROR | 83 |
| HIGH_JITTER | 79 |
| PASS_GEMINI | 68 |
| GEMINI_QFAIL | 17 |
| GEMINI_TIMEOUT | 13 |
| GEMINI_SUSTAIN_FAIL | 6 |
| GEMINI_NET_ERR_35 | 5 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 75 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 6 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 19 |
| vless | reality | tcp | other | 12 |
| vless | reality | xhttp | other | 5 |
| vless | tls | ws | 443 | 3 |
| vmess | tls | tcp | other | 2 |
| vless | tls | xhttp | other | 1 |
| vless | tls | grpc | other | 1 |
| trojan | tls | tcp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 87.48 | 122.38 | 122.38 | 128.71 | 6.32 | 100% |
| 2 | US | 86.57 | 144.74 | 144.74 | 147.6 | 2.85 | 100% |
| 3 | US | 78.91 | 249.15 | 249.15 | 258.35 | 9.21 | 100% |
| 4 | US | 78.16 | 145.58 | 145.58 | 207.79 | 62.2 | 100% |
| 5 | US | 75.75 | 297.55 | 297.55 | 310.76 | 13.22 | 100% |
| 6 | US | 73.89 | 219.0 | 219.0 | 278.56 | 59.55 | 100% |
| 7 | DE | 72.27 | 414.41 | 414.41 | 419.68 | 5.27 | 100% |
| 8 | DE | 72.06 | 436.8 | 436.8 | 439.01 | 2.21 | 100% |
| 9 | NL | 71.55 | 407.97 | 407.97 | 418.41 | 10.43 | 100% |
| 10 | DE | 71.18 | 416.08 | 416.08 | 426.91 | 10.82 | 100% |
| 11 | DE | 71.02 | 453.16 | 453.16 | 457.7 | 4.53 | 100% |
| 12 | DE | 69.81 | 458.76 | 458.76 | 468.72 | 9.95 | 100% |
| 13 | FI | 69.15 | 520.7 | 520.7 | 523.56 | 2.86 | 100% |
| 14 | NL | 68.65 | 515.72 | 515.72 | 521.95 | 6.23 | 100% |
| 15 | FI | 68.48 | 485.92 | 485.92 | 498.32 | 12.41 | 100% |
| 16 | DE | 68.15 | 545.76 | 545.76 | 549.86 | 4.11 | 100% |
| 17 | FR | 67.97 | 386.75 | 386.75 | 428.31 | 41.56 | 100% |
| 18 | NL | 67.74 | 404.29 | 404.29 | 442.06 | 37.77 | 100% |
| 19 | GB | 67.65 | 421.22 | 421.22 | 454.58 | 33.36 | 100% |
| 20 | NL | 67.48 | 418.97 | 418.97 | 454.35 | 35.38 | 100% |
| 21 | FI | 67.27 | 521.28 | 521.28 | 534.3 | 13.03 | 100% |
| 22 | SE | 66.19 | 541.16 | 541.16 | 557.17 | 16.01 | 100% |
| 23 | DE | 65.77 | 466.55 | 466.55 | 502.41 | 35.86 | 100% |
| 24 | US | 63.81 | 259.16 | 259.16 | 461.71 | 202.55 | 100% |
| 25 | DE | 63.38 | 743.29 | 743.29 | 746.6 | 3.31 | 100% |
| 26 | US | 60.66 | 395.97 | 395.97 | 535.29 | 139.32 | 100% |
| 27 | FI | 60.06 | 502.32 | 502.32 | 589.02 | 86.7 | 100% |
| 28 | SE | 59.39 | 930.41 | 930.41 | 936.27 | 5.86 | 100% |
| 29 | NL | 59.25 | 471.17 | 471.17 | 587.56 | 116.38 | 100% |
| 30 | DE | 58.48 | 279.88 | 279.88 | 661.62 | 381.74 | 100% |
| 31 | US | 58.09 | 379.5 | 379.5 | 606.17 | 226.67 | 100% |
| 32 | SG | 57.24 | 933.19 | 933.19 | 951.77 | 18.58 | 100% |
| 33 | NL | 57.17 | 899.86 | 899.86 | 922.77 | 22.92 | 100% |
| 34 | SG | 56.94 | 895.17 | 895.17 | 920.36 | 25.19 | 100% |
| 35 | SG | 56.89 | 893.75 | 893.75 | 919.5 | 25.75 | 100% |
| 36 | US | 56.32 | 346.35 | 346.35 | 702.72 | 356.37 | 100% |
| 37 | SG | 56.23 | 917.31 | 917.31 | 945.07 | 27.76 | 100% |
| 38 | TR | 55.64 | 615.55 | 615.55 | 724.08 | 108.53 | 100% |
| 39 | US | 54.56 | 431.06 | 431.06 | 730.19 | 299.14 | 100% |
| 40 | NL | 48.62 | 577.03 | 577.03 | 991.47 | 414.45 | 100% |
| 41 | DE | 48.41 | 804.49 | 804.49 | 993.2 | 188.71 | 100% |
| 42 | NL | 47.88 | 1283.01 | 1283.01 | 1345.07 | 62.06 | 100% |
| 43 | US | 45.42 | 746.98 | 746.98 | 974.54 | 227.56 | 80% |
| 44 | NL | 45.16 | 573.07 | 573.07 | 1358.25 | 785.18 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 140 | 50 | 32 | 9 | 5 | 10.0% | OK |
| miladtahanian/sub.txt | 625 | 572 | 21 | 5 | 1 | 0.2% | OK |
| R3ZARAHIMI/Original-Configs.txt | 137 | 52 | 16 | 4 | 3 | 5.8% | OK |
| roosterkid/V2RAY_RAW.txt | 37 | 5 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 122 | 65 | 6 | 3 | 1 | 1.5% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 2 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 70 | 20 | 11 | 8 | 3 | 15.0% | OK |
| Au1rxx/v2ray-base64.txt | 1339 | 120 | 59 | 8 | 5 | 4.2% | OK |
| 0xRadikal/configs.txt | 750 | 78 | 50 | 9 | 5 | 6.4% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6003 | 527 | 19 | 4 | 2 | 0.4% | OK |
| F0rc3Run/proxies.txt | 104 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 35 | 17 | 2 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2298 | 427 | 32 | 2 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 720 | 108 | 24 | 5 | 1 | 0.9% | OK |
| liketolivefree/sub.txt | 65 | 46 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1653 | 594 | 6 | 1 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 548 | 143 | 20 | 2 | 1 | 0.7% | OK |
| mheidari98/vless | 8629 | 4387 | 156 | 31 | 16 | 0.4% | OK |
| mehrtat/vless.txt | 38 | 1 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt