# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50398696067
- **Date UTC:** 2026-12-18 22:17
- **Duration:** 8.28 min
- **Runtime Budget:** 8.28 / 90.0 min (9.2%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=380, ws_non_443=717
- TCP precheck: dropped=349 (reachable endpoints: 2910/3189 in 11.56s)
- Tested: 4302
- Alive: 485
- Allowed country: 398
- Iran alive: 0
- Gemini pass: 65
- Quality fail: 14 (dl=1, jitter=3, ka=9, up=1)
- Sustained fail: 2 (drop=2)
- Low score reject: 1
- Egress IP dedup: 3
- GreyNoise reject: 1
- Timeouts: 1194 (ping=1186, xray_port=0, gemini=8, in-flight=0)
- Xray config errors: 85 | Ping conn errors: 2498
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 44 (Gemini: 44, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 613.98 ms
- Median P95: 740.24 ms
- Median jitter: 41.0 ms
- Mean probe success rate: 89.7%
- Mean Gemini quality score: 65.43

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2498 |
| PING_TIMEOUT | 1186 |
| GEMINI_BLOCKED | 316 |
| OTHER_COUNTRY | 87 |
| XRAY_CONFIG_ERROR | 85 |
| PASS_GEMINI | 49 |
| HIGH_JITTER | 48 |
| GEMINI_QFAIL | 14 |
| GEMINI_NET_ERR_35 | 9 |
| GEMINI_TIMEOUT | 8 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 82 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 21 |
| vless | reality | tcp | other | 11 |
| vmess | tls | tcp | other | 7 |
| vless | reality | xhttp | other | 2 |
| vless | tls | tcp | other | 1 |
| vless | tls | ws | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 83.48 | 95.05 | 95.05 | 141.76 | 46.72 | 100% |
| 2 | US | 83.10 | 187.75 | 187.75 | 193.62 | 5.86 | 100% |
| 3 | US | 82.05 | 183.08 | 183.08 | 196.13 | 13.05 | 100% |
| 4 | US | 81.17 | 225.19 | 225.19 | 229.54 | 4.35 | 100% |
| 5 | US | 76.41 | 275.31 | 275.31 | 291.06 | 15.75 | 100% |
| 6 | US | 75.18 | 239.67 | 239.67 | 276.92 | 37.25 | 100% |
| 7 | US | 70.48 | 191.76 | 191.76 | 274.35 | 82.59 | 80% |
| 8 | US | 69.61 | 204.29 | 204.29 | 336.53 | 132.24 | 100% |
| 9 | NL | 69.33 | 485.28 | 485.28 | 493.03 | 7.75 | 100% |
| 10 | DE | 68.99 | 509.93 | 509.93 | 515.28 | 5.35 | 100% |
| 11 | FR | 68.98 | 498.74 | 498.74 | 506.04 | 7.3 | 100% |
| 12 | DE | 68.86 | 504.79 | 504.79 | 511.72 | 6.93 | 100% |
| 13 | DE | 68.69 | 512.2 | 512.2 | 518.78 | 6.58 | 100% |
| 14 | US | 68.39 | 476.42 | 476.42 | 491.26 | 14.84 | 100% |
| 15 | DE | 68.39 | 497.14 | 497.14 | 508.02 | 10.88 | 100% |
| 16 | DE | 68.19 | 504.57 | 504.57 | 515.2 | 10.63 | 100% |
| 17 | DE | 67.31 | 529.48 | 529.48 | 540.8 | 11.32 | 100% |
| 18 | NL | 67.28 | 513.49 | 513.49 | 527.86 | 14.37 | 100% |
| 19 | FI | 67.18 | 563.78 | 563.78 | 570.23 | 6.46 | 100% |
| 20 | DE | 67.07 | 491.69 | 491.69 | 511.73 | 20.05 | 100% |
| 21 | DE | 66.29 | 481.09 | 481.09 | 509.05 | 27.96 | 100% |
| 22 | TR | 66.23 | 608.11 | 608.11 | 613.23 | 5.12 | 100% |
| 23 | DE | 65.89 | 485.27 | 485.27 | 515.26 | 29.99 | 100% |
| 24 | FI | 65.79 | 574.15 | 574.15 | 586.81 | 12.66 | 100% |
| 25 | DE | 65.46 | 522.26 | 522.26 | 546.88 | 24.62 | 100% |
| 26 | US | 65.41 | 494.47 | 494.47 | 525.9 | 31.44 | 100% |
| 27 | NL | 65.25 | 567.78 | 567.78 | 584.86 | 17.08 | 100% |
| 28 | FI | 64.22 | 717.61 | 717.61 | 719.5 | 1.89 | 100% |
| 29 | DE | 63.65 | 548.58 | 548.58 | 581.1 | 32.52 | 100% |
| 30 | NL | 62.61 | 554.11 | 554.11 | 594.04 | 39.93 | 100% |
| 31 | AU | 62.50 | 720.1 | 720.1 | 730.96 | 10.86 | 100% |
| 32 | GB | 62.45 | 610.99 | 610.99 | 639.55 | 28.56 | 100% |
| 33 | DE | 62.09 | 719.24 | 719.24 | 732.64 | 13.4 | 100% |
| 34 | DE | 61.16 | 518.56 | 518.56 | 584.14 | 65.58 | 100% |
| 35 | DE | 60.50 | 755.08 | 755.08 | 773.73 | 18.65 | 100% |
| 36 | NL | 59.99 | 375.87 | 375.87 | 548.88 | 173.01 | 100% |
| 37 | DE | 58.74 | 734.34 | 734.34 | 769.56 | 35.22 | 100% |
| 38 | US | 58.40 | 819.58 | 819.58 | 843.94 | 24.36 | 100% |
| 39 | DE | 53.09 | 699.48 | 699.48 | 819.96 | 120.48 | 100% |
| 40 | SG | 52.33 | 1290.71 | 1290.71 | 1310.55 | 19.84 | 100% |
| 41 | NL | 50.89 | 785.0 | 785.0 | 915.8 | 130.8 | 100% |
| 42 | US | 50.42 | 1339.54 | 1339.54 | 1370.0 | 30.46 | 100% |
| 43 | DE | 48.04 | 823.95 | 823.95 | 1013.49 | 189.54 | 100% |
| 44 | DE | 47.23 | 551.28 | 551.28 | 1140.33 | 589.05 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 1262 | 219 | 146 | 21 | 14 | 6.4% | OK |
| miladtahanian/sub.txt | 176 | 77 | 15 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 127 | 29 | 7 | 1 | 1 | 3.4% | OK |
| roosterkid/V2RAY_RAW.txt | 44 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 127 | 60 | 4 | 1 | 1 | 1.7% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 2 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 447 | 13 | 8 | 1 | 1 | 7.7% | OK |
| Au1rxx/v2ray-base64.txt | 1597 | 31 | 10 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 1773 | 126 | 56 | 6 | 4 | 3.2% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7172 | 501 | 12 | 2 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 222 | 0 | 0 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 218 | 43 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2212 | 223 | 11 | 2 | 2 | 0.9% | OK |
| Farid-Karimi/mixed_iran.txt | 720 | 84 | 18 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 361 | 64 | 18 | 7 | 6 | 9.4% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1479 | 512 | 57 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 910 | 247 | 13 | 2 | 0 | 0.0% | OK |
| mheidari98/vless | 7420 | 3456 | 108 | 22 | 14 | 0.4% | OK |
| mehrtat/vless.txt | 57 | 0 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt