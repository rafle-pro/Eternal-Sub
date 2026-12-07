# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/47903707755
- **Date UTC:** 2026-12-07 19:59
- **Duration:** 10.48 min
- **Runtime Budget:** 10.48 / 90.0 min (11.6%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=392, ws_non_443=1023
- TCP precheck: dropped=538 (reachable endpoints: 3202/3622 in 17.14s)
- Tested: 4990
- Alive: 400
- Allowed country: 272
- Iran alive: 0
- Gemini pass: 98
- Quality fail: 27 (dl=7, jitter=4, ka=15, up=1)
- Sustained fail: 5 (drop=5)
- Low score reject: 10
- Egress IP dedup: 14
- GreyNoise reject: 0
- Timeouts: 1619 (ping=1612, xray_port=0, gemini=7, in-flight=0)
- Xray config errors: 85 | Ping conn errors: 2807
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 42 (Gemini: 42, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 895.96 ms
- Median P95: 1174.17 ms
- Median jitter: 116.2 ms
- Mean probe success rate: 82.8%
- Mean Gemini quality score: 62.91

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2807 |
| PING_TIMEOUT | 1612 |
| GEMINI_BLOCKED | 166 |
| OTHER_COUNTRY | 128 |
| HIGH_JITTER | 86 |
| XRAY_CONFIG_ERROR | 85 |
| PASS_GEMINI | 66 |
| GEMINI_QFAIL | 27 |
| GEMINI_TIMEOUT | 7 |
| GEMINI_SUSTAIN_FAIL | 5 |
| GEMINI_NET_ERR_35 | 1 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 75 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 7 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |
| common/errors: The feature gRPC transport (with unnecessary costs, etc.) is deprecated, not recommended for using and might be removed. Plea | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 19 |
| vless | reality | tcp | other | 7 |
| vless | tls | ws | 443 | 4 |
| vmess | tls | tcp | other | 4 |
| vless | reality | xhttp | other | 4 |
| vless | tls | xhttp | 443 | 2 |
| vless | reality | xhttp | 443 | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 94.55 | 43.79 | 43.79 | 48.05 | 4.26 | 100% |
| 2 | US | 92.02 | 67.53 | 67.53 | 73.45 | 5.92 | 100% |
| 3 | US | 87.68 | 107.03 | 107.03 | 118.43 | 11.4 | 100% |
| 4 | US | 81.53 | 124.58 | 124.58 | 168.86 | 44.28 | 100% |
| 5 | US | 77.40 | 306.59 | 306.59 | 308.81 | 2.22 | 100% |
| 6 | US | 76.34 | 197.27 | 197.27 | 245.17 | 47.9 | 100% |
| 7 | CA | 71.72 | 334.72 | 334.72 | 363.2 | 28.47 | 100% |
| 8 | US | 70.11 | 113.36 | 113.36 | 376.72 | 263.36 | 100% |
| 9 | US | 68.54 | 237.6 | 237.6 | 356.61 | 119.0 | 100% |
| 10 | AU | 66.71 | 596.9 | 596.9 | 601.07 | 4.17 | 100% |
| 11 | NL | 65.36 | 639.67 | 639.67 | 645.11 | 5.45 | 100% |
| 12 | DE | 64.52 | 638.24 | 638.24 | 648.45 | 10.22 | 100% |
| 13 | SG | 64.47 | 704.17 | 704.17 | 706.32 | 2.15 | 100% |
| 14 | DE | 64.43 | 700.7 | 700.7 | 703.4 | 2.7 | 100% |
| 15 | FR | 63.49 | 611.07 | 611.07 | 632.11 | 21.03 | 100% |
| 16 | NL | 63.40 | 589.27 | 589.27 | 614.99 | 25.72 | 100% |
| 17 | NL | 63.27 | 608.56 | 608.56 | 631.61 | 23.05 | 100% |
| 18 | SG | 63.07 | 711.16 | 711.16 | 719.88 | 8.72 | 100% |
| 19 | SG | 62.74 | 696.98 | 696.98 | 709.46 | 12.48 | 100% |
| 20 | DE | 62.61 | 633.67 | 633.67 | 656.83 | 23.16 | 100% |
| 21 | FR | 62.15 | 596.47 | 596.47 | 630.44 | 33.97 | 100% |
| 22 | SG | 62.15 | 705.29 | 705.29 | 720.25 | 14.97 | 100% |
| 23 | DE | 62.13 | 668.87 | 668.87 | 689.41 | 20.54 | 100% |
| 24 | CH | 61.82 | 697.98 | 697.98 | 716.09 | 18.11 | 100% |
| 25 | SE | 61.15 | 707.42 | 707.42 | 728.6 | 21.18 | 100% |
| 26 | DE | 61.12 | 729.62 | 729.62 | 747.73 | 18.11 | 100% |
| 27 | GB | 60.95 | 584.11 | 584.11 | 631.93 | 47.82 | 100% |
| 28 | US | 59.33 | 859.81 | 859.81 | 873.02 | 13.21 | 100% |
| 29 | US | 58.97 | 723.24 | 723.24 | 758.46 | 35.22 | 100% |
| 30 | SG | 58.28 | 837.41 | 837.41 | 860.26 | 22.85 | 100% |
| 31 | DE | 54.32 | 1051.64 | 1051.64 | 1078.39 | 26.75 | 100% |
| 32 | GB | 53.05 | 585.33 | 585.33 | 774.25 | 188.92 | 100% |
| 33 | FR | 52.56 | 588.11 | 588.11 | 790.83 | 202.72 | 100% |
| 34 | SG | 52.05 | 1134.98 | 1134.98 | 1171.27 | 36.29 | 100% |
| 35 | GB | 51.86 | 784.66 | 784.66 | 895.36 | 110.69 | 100% |
| 36 | US | 51.64 | 930.93 | 930.93 | 1003.67 | 72.74 | 100% |
| 37 | NL | 51.38 | 741.62 | 741.62 | 880.55 | 138.93 | 100% |
| 38 | FR | 51.06 | 758.89 | 758.89 | 840.96 | 82.07 | 80% |
| 39 | DE | 51.01 | 962.78 | 962.78 | 1037.4 | 74.62 | 100% |
| 40 | DE | 48.67 | 702.94 | 702.94 | 956.38 | 253.44 | 100% |
| 41 | SG | 47.51 | 896.23 | 896.23 | 1064.52 | 168.29 | 100% |
| 42 | AE | 45.28 | 1779.69 | 1779.69 | 1823.76 | 44.07 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 228 | 121 | 30 | 9 | 4 | 3.3% | OK |
| miladtahanian/sub.txt | 214 | 145 | 27 | 17 | 1 | 0.7% | OK |
| R3ZARAHIMI/Original-Configs.txt | 133 | 47 | 9 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 20 | 3 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 119 | 56 | 3 | 1 | 1 | 1.8% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 71 | 30 | 17 | 7 | 5 | 16.7% | OK |
| Au1rxx/v2ray-base64.txt | 1437 | 107 | 42 | 9 | 6 | 5.6% | OK |
| 0xRadikal/configs.txt | 665 | 91 | 47 | 9 | 5 | 5.5% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 5879 | 616 | 21 | 6 | 2 | 0.3% | OK |
| F0rc3Run/proxies.txt | 97 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 185 | 86 | 1 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2220 | 356 | 15 | 3 | 2 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 567 | 104 | 12 | 1 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 222 | 87 | 1 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1400 | 449 | 10 | 2 | 1 | 0.2% | OK |
| radarhub.top/vless.txt | 679 | 214 | 31 | 9 | 2 | 0.9% | OK |
| mheidari98/vless | 8760 | 4368 | 134 | 25 | 13 | 0.3% | OK |
| mehrtat/vless.txt | 77 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt