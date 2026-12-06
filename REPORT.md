# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47654715534
- **Date UTC:** 2026-12-06 13:33
- **Duration:** 9.86 min
- **Runtime Budget:** 9.86 / 90.0 min (11.0%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=410, ws_non_443=1139
- TCP precheck: dropped=506 (reachable endpoints: 3101/3463 in 11.31s)
- Tested: 4906
- Alive: 474
- Allowed country: 347
- Iran alive: 0
- Gemini pass: 61
- Quality fail: 22 (dl=1, jitter=9, ka=10, up=2)
- Sustained fail: 4 (drop=4)
- Low score reject: 1
- Egress IP dedup: 9
- GreyNoise reject: 0
- Timeouts: 1434 (ping=1426, xray_port=0, gemini=8, in-flight=0)
- Xray config errors: 88 | Ping conn errors: 2851
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 25 (Gemini: 25, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 861.31 ms
- Median P95: 1047.74 ms
- Median jitter: 88.79 ms
- Mean probe success rate: 85.3%
- Mean Gemini quality score: 65.21

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2851 |
| PING_TIMEOUT | 1426 |
| GEMINI_BLOCKED | 272 |
| OTHER_COUNTRY | 127 |
| XRAY_CONFIG_ERROR | 88 |
| HIGH_JITTER | 67 |
| PASS_GEMINI | 35 |
| GEMINI_QFAIL | 22 |
| GEMINI_TIMEOUT | 8 |
| GEMINI_NET_ERR_35 | 5 |
| GEMINI_SUSTAIN_FAIL | 4 |
| GEMINI_NET_ERR_56 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 81 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 6 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 10 |
| vless | reality | tcp | other | 5 |
| vless | tls | xhttp | 443 | 3 |
| vmess | tls | tcp | other | 2 |
| vless | reality | xhttp | other | 2 |
| vless | tls | ws | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 89.62 | 96.36 | 96.36 | 102.13 | 5.76 | 100% |
| 2 | US | 88.23 | 117.64 | 117.64 | 122.01 | 4.38 | 100% |
| 3 | US | 83.58 | 182.08 | 182.08 | 187.33 | 5.24 | 100% |
| 4 | US | 78.54 | 235.86 | 235.86 | 251.23 | 15.37 | 100% |
| 5 | US | 77.28 | 290.62 | 290.62 | 297.25 | 6.63 | 100% |
| 6 | US | 75.65 | 114.56 | 114.56 | 239.89 | 125.34 | 100% |
| 7 | DE | 65.53 | 632.77 | 632.77 | 638.22 | 5.44 | 100% |
| 8 | DE | 65.06 | 574.16 | 574.16 | 591.34 | 17.18 | 100% |
| 9 | NL | 64.90 | 610.57 | 610.57 | 622.7 | 12.13 | 100% |
| 10 | GB | 64.90 | 618.38 | 618.38 | 629.32 | 10.94 | 100% |
| 11 | NL | 64.79 | 611.34 | 611.34 | 624.04 | 12.7 | 100% |
| 12 | AU | 63.96 | 609.08 | 609.08 | 627.34 | 18.26 | 100% |
| 13 | FR | 63.52 | 587.84 | 587.84 | 612.96 | 25.12 | 100% |
| 14 | DE | 63.04 | 714.95 | 714.95 | 723.36 | 8.41 | 100% |
| 15 | NL | 62.37 | 679.44 | 679.44 | 696.77 | 17.33 | 100% |
| 16 | DE | 62.10 | 658.06 | 658.06 | 680.58 | 22.52 | 100% |
| 17 | NL | 61.36 | 812.32 | 812.32 | 818.88 | 6.56 | 100% |
| 18 | DE | 60.76 | 821.28 | 821.28 | 830.26 | 8.98 | 100% |
| 19 | TR | 59.81 | 775.55 | 775.55 | 796.0 | 20.46 | 100% |
| 20 | DE | 55.78 | 701.84 | 701.84 | 776.45 | 74.61 | 100% |
| 21 | SE | 54.43 | 351.45 | 351.45 | 814.71 | 463.25 | 100% |
| 22 | DE | 54.27 | 1124.02 | 1124.02 | 1144.04 | 20.03 | 100% |
| 23 | SG | 53.40 | 819.87 | 819.87 | 894.59 | 74.72 | 100% |
| 24 | FI | 50.28 | 541.94 | 541.94 | 902.96 | 361.02 | 100% |
| 25 | DE | 47.07 | 650.63 | 650.63 | 1059.63 | 409.0 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 163 | 72 | 29 | 2 | 1 | 1.4% | OK |
| miladtahanian/sub.txt | 148 | 112 | 10 | 1 | 1 | 0.9% | OK |
| R3ZARAHIMI/Original-Configs.txt | 118 | 51 | 10 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 33 | 11 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 129 | 55 | 6 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 1 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 114 | 52 | 19 | 3 | 2 | 3.8% | OK |
| Au1rxx/v2ray-base64.txt | 1476 | 126 | 37 | 3 | 1 | 0.8% | OK |
| 0xRadikal/configs.txt | 793 | 114 | 62 | 11 | 8 | 7.0% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6040 | 607 | 10 | 1 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 100 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 206 | 103 | 9 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2194 | 338 | 33 | 1 | 1 | 0.3% | OK |
| Farid-Karimi/mixed_iran.txt | 486 | 85 | 23 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 77 | 0 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1365 | 493 | 20 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 731 | 295 | 42 | 16 | 1 | 0.3% | OK |
| mheidari98/vless | 8866 | 4307 | 161 | 21 | 10 | 0.2% | OK |
| mehrtat/vless.txt | 29 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt