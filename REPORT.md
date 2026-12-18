# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50300088886
- **Date UTC:** 2026-12-18 13:07
- **Duration:** 9.08 min
- **Runtime Budget:** 9.08 / 90.0 min (10.1%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=366, ws_non_443=882
- TCP precheck: dropped=451 (reachable endpoints: 2991/3375 in 13.36s)
- Tested: 4663
- Alive: 356
- Allowed country: 279
- Iran alive: 0
- Gemini pass: 63
- Quality fail: 18 (dl=1, jitter=3, ka=13, up=1)
- Sustained fail: 3 (drop=3)
- Low score reject: 2
- Egress IP dedup: 3
- GreyNoise reject: 0
- Timeouts: 1391 (ping=1386, xray_port=0, gemini=5, in-flight=0)
- Xray config errors: 82 | Ping conn errors: 2781
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 37 (Gemini: 37, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 828.74 ms
- Median P95: 1063.13 ms
- Median jitter: 64.16 ms
- Mean probe success rate: 82.5%
- Mean Gemini quality score: 66.11

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2781 |
| PING_TIMEOUT | 1386 |
| GEMINI_BLOCKED | 206 |
| XRAY_CONFIG_ERROR | 82 |
| OTHER_COUNTRY | 77 |
| HIGH_JITTER | 58 |
| PASS_GEMINI | 42 |
| GEMINI_QFAIL | 18 |
| GEMINI_NET_ERR_35 | 5 |
| GEMINI_TIMEOUT | 5 |
| GEMINI_SUSTAIN_FAIL | 3 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 77 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 4 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 14 |
| vmess | tls | tcp | other | 9 |
| vless | reality | tcp | other | 8 |
| vless | reality | xhttp | other | 2 |
| vless | reality | xhttp | 443 | 2 |
| trojan | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 91.30 | 76.39 | 76.39 | 82.08 | 5.69 | 100% |
| 2 | US | 85.95 | 153.37 | 153.37 | 156.34 | 2.97 | 100% |
| 3 | US | 83.15 | 179.1 | 179.1 | 187.54 | 8.44 | 100% |
| 4 | US | 83.11 | 133.25 | 133.25 | 160.58 | 27.33 | 100% |
| 5 | US | 82.85 | 130.64 | 130.64 | 161.15 | 30.51 | 100% |
| 6 | US | 78.60 | 276.84 | 276.84 | 280.24 | 3.4 | 100% |
| 7 | US | 75.73 | 317.53 | 317.53 | 325.65 | 8.12 | 100% |
| 8 | US | 75.19 | 353.2 | 353.2 | 356.05 | 2.86 | 100% |
| 9 | US | 73.49 | 137.52 | 137.52 | 273.23 | 135.7 | 100% |
| 10 | US | 73.40 | 334.74 | 334.74 | 351.86 | 17.12 | 100% |
| 11 | US | 66.75 | 267.58 | 267.58 | 345.64 | 78.06 | 80% |
| 12 | US | 66.66 | 582.73 | 582.73 | 589.18 | 6.45 | 100% |
| 13 | NL | 66.20 | 620.94 | 620.94 | 624.46 | 3.51 | 100% |
| 14 | DE | 66.09 | 648.65 | 648.65 | 649.25 | 0.59 | 100% |
| 15 | US | 65.90 | 319.79 | 319.79 | 418.15 | 98.36 | 100% |
| 16 | DE | 65.69 | 657.48 | 657.48 | 659.01 | 1.53 | 100% |
| 17 | DE | 65.66 | 655.99 | 655.99 | 657.84 | 1.85 | 100% |
| 18 | DE | 65.56 | 657.79 | 657.79 | 659.89 | 2.09 | 100% |
| 19 | NL | 65.48 | 587.08 | 587.08 | 599.47 | 12.39 | 100% |
| 20 | FR | 65.26 | 648.65 | 648.65 | 653.43 | 4.79 | 100% |
| 21 | NL | 64.83 | 615.18 | 615.18 | 627.05 | 11.87 | 100% |
| 22 | DE | 63.79 | 664.84 | 664.84 | 675.55 | 10.71 | 100% |
| 23 | DE | 62.84 | 711.66 | 711.66 | 721.61 | 9.94 | 100% |
| 24 | NL | 61.81 | 734.69 | 734.69 | 747.78 | 13.09 | 100% |
| 25 | NL | 61.79 | 708.35 | 708.35 | 725.12 | 16.76 | 100% |
| 26 | DE | 60.97 | 689.39 | 689.39 | 714.8 | 25.41 | 100% |
| 27 | GB | 60.55 | 710.57 | 710.57 | 735.57 | 24.99 | 100% |
| 28 | FR | 59.20 | 654.57 | 654.57 | 702.07 | 47.5 | 100% |
| 29 | FR | 59.08 | 705.05 | 705.05 | 742.81 | 37.76 | 100% |
| 30 | DE | 58.85 | 647.87 | 647.87 | 674.02 | 26.15 | 80% |
| 31 | FI | 58.43 | 828.74 | 828.74 | 851.68 | 22.94 | 100% |
| 32 | AU | 57.79 | 935.18 | 935.18 | 949.95 | 14.78 | 100% |
| 33 | TR | 56.76 | 719.39 | 719.39 | 777.12 | 57.73 | 100% |
| 34 | NL | 55.83 | 556.23 | 556.23 | 691.96 | 135.72 | 100% |
| 35 | FI | 47.29 | 895.81 | 895.81 | 1070.82 | 175.01 | 100% |
| 36 | DE | 47.14 | 714.37 | 714.37 | 1033.89 | 319.53 | 100% |
| 37 | US | 46.95 | 1532.63 | 1532.63 | 1578.63 | 46.0 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 1190 | 253 | 128 | 28 | 20 | 7.9% | OK |
| miladtahanian/sub.txt | 184 | 74 | 11 | 2 | 1 | 1.4% | OK |
| R3ZARAHIMI/Original-Configs.txt | 132 | 39 | 6 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 35 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 124 | 58 | 2 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 358 | 9 | 6 | 0 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1485 | 27 | 7 | 1 | 1 | 3.7% | OK |
| 0xRadikal/configs.txt | 1309 | 86 | 32 | 2 | 2 | 2.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7098 | 523 | 9 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 248 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 218 | 44 | 1 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2170 | 246 | 6 | 2 | 2 | 0.8% | OK |
| Farid-Karimi/mixed_iran.txt | 624 | 89 | 12 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 270 | 99 | 2 | 0 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1572 | 579 | 4 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 766 | 251 | 25 | 6 | 1 | 0.4% | OK |
| mheidari98/vless | 8070 | 3921 | 105 | 21 | 10 | 0.3% | OK |
| mehrtat/vless.txt | 74 | 1 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt