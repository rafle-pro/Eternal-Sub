# Github-Gemini — Build Report (v2.4)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50518077433
- **Date UTC:** 2026-12-19 17:44
- **Duration:** 9.43 min
- **Runtime Budget:** 9.43 / 90.0 min (10.5%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=477, ws_non_443=891
- TCP precheck: dropped=864 (reachable endpoints: 3061/3789 in 20.18s)
- Tested: 4673
- Alive: 361
- Allowed country: 275
- Iran alive: 0
- Gemini pass: 59
- Quality fail: 19 (dl=1, jitter=9, ka=7, up=2)
- Sustained fail: 2 (drop=2)
- Low score reject: 1
- Egress IP dedup: 5
- GreyNoise reject: 1
- Timeouts: 1464 (ping=1458, xray_port=0, singbox_port=0, gemini=6, in-flight=0)
- Core config errors: xray=96, sing-box=0 | Ping conn errors: 2701
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 31 (Gemini: 31, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 823.9 ms
- Median P95: 1064.56 ms
- Median jitter: 78.27 ms
- Mean probe success rate: 79.8%
- Mean Gemini quality score: 64.24

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2701 |
| PING_TIMEOUT | 1458 |
| GEMINI_BLOCKED | 197 |
| XRAY_CONFIG_ERROR | 96 |
| OTHER_COUNTRY | 86 |
| HIGH_JITTER | 57 |
| PASS_GEMINI | 38 |
| GEMINI_QFAIL | 19 |
| GEMINI_NET_ERR_35 | 13 |
| GEMINI_TIMEOUT | 6 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Top core startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 92 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 2 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 14 |
| vless | reality | tcp | other | 7 |
| vmess | tls | tcp | other | 4 |
| trojan | tls | tcp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |
| vless | reality | xhttp | other | 1 |
| anytls | tls | tcp | other | 1 |
| vless | reality | grpc | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 87.61 | 129.45 | 129.45 | 132.57 | 3.12 | 100% |
| 2 | US | 84.86 | 128.19 | 128.19 | 146.55 | 18.37 | 100% |
| 3 | US | 80.88 | 235.69 | 235.69 | 238.57 | 2.88 | 100% |
| 4 | US | 79.50 | 165.47 | 165.47 | 203.27 | 37.8 | 100% |
| 5 | US | 75.99 | 327.95 | 327.95 | 332.3 | 4.35 | 100% |
| 6 | US | 75.13 | 148.02 | 148.02 | 245.39 | 97.37 | 100% |
| 7 | US | 74.86 | 313.05 | 313.05 | 327.2 | 14.14 | 100% |
| 8 | US | 71.67 | 224.71 | 224.71 | 306.58 | 81.87 | 100% |
| 9 | NL | 66.49 | 623.64 | 623.64 | 625.39 | 1.74 | 100% |
| 10 | DE | 66.03 | 627.69 | 627.69 | 631.21 | 3.52 | 100% |
| 11 | NL | 65.26 | 650.59 | 650.59 | 655.1 | 4.51 | 100% |
| 12 | AU | 65.16 | 668.88 | 668.88 | 671.66 | 2.78 | 100% |
| 13 | NL | 64.27 | 654.37 | 654.37 | 663.76 | 9.39 | 100% |
| 14 | NL | 64.11 | 625.2 | 625.2 | 639.85 | 14.65 | 100% |
| 15 | NL | 63.84 | 628.63 | 628.63 | 644.41 | 15.78 | 100% |
| 16 | DE | 63.63 | 638.47 | 638.47 | 654.03 | 15.56 | 100% |
| 17 | NL | 63.25 | 654.0 | 654.0 | 669.56 | 15.56 | 100% |
| 18 | FR | 62.84 | 647.65 | 647.65 | 666.85 | 19.2 | 100% |
| 19 | DE | 62.84 | 683.07 | 683.07 | 696.9 | 13.83 | 100% |
| 20 | US | 62.81 | 164.36 | 164.36 | 618.71 | 454.35 | 100% |
| 21 | FR | 62.46 | 614.54 | 614.54 | 642.33 | 27.78 | 100% |
| 22 | FR | 62.19 | 633.74 | 633.74 | 659.88 | 26.15 | 100% |
| 23 | DE | 61.42 | 603.12 | 603.12 | 641.82 | 38.7 | 100% |
| 24 | TR | 60.48 | 752.75 | 752.75 | 771.86 | 19.1 | 100% |
| 25 | US | 53.09 | 948.13 | 948.13 | 1000.0 | 51.87 | 100% |
| 26 | NL | 50.23 | 395.13 | 395.13 | 1114.14 | 719.01 | 100% |
| 27 | DE | 49.70 | 826.51 | 826.51 | 967.42 | 140.9 | 100% |
| 28 | DE | 49.14 | 735.23 | 735.23 | 943.88 | 208.65 | 100% |
| 29 | NL | 48.84 | 716.67 | 716.67 | 950.98 | 234.3 | 100% |
| 30 | GB | 46.49 | 931.88 | 931.88 | 1114.51 | 182.62 | 100% |
| 31 | SG | 46.41 | 683.13 | 683.13 | 1091.59 | 408.46 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 1 | 1 | 0 | 0 | 0 | 0.0% | OK |
| wiki/anytls.txt | 30 | 30 | 2 | 1 | 1 | 3.3% | OK |
| hamedcode/top100.txt | 71 | 26 | 6 | 1 | 0 | 0.0% | OK |
| rtwo2/top.txt | 545 | 135 | 71 | 10 | 7 | 5.2% | OK |
| pourih/verified.txt | 678 | 25 | 19 | 6 | 3 | 12.0% | OK |
| miladtahanian/sub.txt | 199 | 68 | 7 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 121 | 39 | 5 | 1 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 67 | 2 | 2 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 127 | 60 | 2 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 332 | 10 | 3 | 1 | 1 | 10.0% | OK |
| Au1rxx/v2ray-base64.txt | 1651 | 19 | 5 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2013 | 98 | 34 | 2 | 2 | 2.0% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7640 | 460 | 7 | 1 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 225 | 1 | 1 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 202 | 62 | 3 | 1 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2229 | 181 | 12 | 1 | 1 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 206 | 28 | 3 | 1 | 1 | 3.6% | OK |
| liketolivefree/sub.txt | 361 | 68 | 16 | 4 | 0 | 0.0% | OK |
| barry-far/Sub4.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1467 | 515 | 12 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 901 | 217 | 27 | 8 | 2 | 0.9% | OK |
| mheidari98/vless | 7527 | 3428 | 69 | 11 | 10 | 0.3% | OK |
| mehrtat/vless.txt | 85 | 1 | 0 | 0 | 0 | 0.0% | OK |
| hamedcode/vless.txt | 6049 | 243 | 9 | 1 | 1 | 0.4% | OK |
| rtwo2/vless.txt | 1000 | 536 | 0 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 589 | 46 | 8 | 2 | 0.3% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt