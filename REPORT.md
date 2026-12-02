# Github-Gemini — Build Report (v2.3)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46934444176
- **Date UTC:** 2026-12-02 17:55
- **Duration:** 10.27 min
- **Runtime Budget:** 10.27 / 90.0 min (11.4%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=493, ws_non_443=705
- TCP precheck: dropped=621 (reachable endpoints: 2903/3357 in 13.7s)
- Tested: 5053
- Alive: 578
- Allowed country: 416
- Iran alive: 0
- Gemini pass: 64
- Quality fail: 19 (dl=5, jitter=3, ka=10, up=1)
- Sustained fail: 0
- Low score reject: 5
- Egress IP dedup: 7
- GreyNoise reject: 0
- Timeouts: 1498 (ping=1488, xray_port=0, gemini=10, in-flight=0)
- Xray config errors: 82 | Ping conn errors: 2817
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 33 (Gemini: 33, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 759.84 ms
- Median P95: 1021.16 ms
- Median jitter: 122.29 ms
- Mean probe success rate: 84.6%
- Mean Gemini quality score: 62.51

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2817 |
| PING_TIMEOUT | 1488 |
| GEMINI_BLOCKED | 333 |
| OTHER_COUNTRY | 162 |
| HIGH_JITTER | 88 |
| XRAY_CONFIG_ERROR | 82 |
| PASS_GEMINI | 45 |
| GEMINI_QFAIL | 19 |
| GEMINI_TIMEOUT | 10 |
| GEMINI_NET_ERR_35 | 7 |
| GEMINI_NET_ERR_60 | 2 |

## Top Xray startup errors

| Error | Count |
|---|---:|
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: failed to bui | 76 |
| Failed to start: main: failed to load config files: > infra/conf: failed to build outbound config with tag proxy > infra/conf: vless without | 5 |
| common/errors: The feature WebSocket transport (with ALPN http/1.1, etc.) is deprecated, not recommended for using and might be removed. Ple | 1 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 14 |
| vless | tls | xhttp | 443 | 5 |
| vless | reality | tcp | other | 4 |
| vmess | tls | tcp | other | 3 |
| vless | tls | ws | 443 | 2 |
| vless | reality | xhttp | 443 | 2 |
| vless | reality | xhttp | other | 1 |
| vless | reality | grpc | other | 1 |
| vless | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | US | 81.25 | 143.52 | 143.52 | 179.19 | 35.67 | 100% |
| 2 | US | 81.10 | 64.93 | 64.93 | 165.3 | 100.37 | 100% |
| 3 | US | 77.75 | 99.48 | 99.48 | 208.75 | 109.27 | 100% |
| 4 | US | 75.99 | 126.55 | 126.55 | 232.75 | 106.19 | 100% |
| 5 | US | 68.02 | 484.09 | 484.09 | 499.61 | 15.53 | 100% |
| 6 | GB | 67.17 | 538.68 | 538.68 | 549.21 | 10.52 | 100% |
| 7 | NL | 67.11 | 592.02 | 592.02 | 594.8 | 2.78 | 100% |
| 8 | FR | 66.56 | 561.26 | 561.26 | 571.54 | 10.28 | 100% |
| 9 | NL | 66.48 | 624.18 | 624.18 | 625.91 | 1.73 | 100% |
| 10 | DE | 65.95 | 567.58 | 567.58 | 580.37 | 12.79 | 100% |
| 11 | FR | 65.27 | 554.33 | 554.33 | 573.76 | 19.43 | 100% |
| 12 | AU | 64.97 | 607.96 | 607.96 | 620.11 | 12.15 | 100% |
| 13 | DE | 64.82 | 604.96 | 604.96 | 618.48 | 13.52 | 100% |
| 14 | DE | 64.06 | 627.23 | 627.23 | 641.85 | 14.62 | 100% |
| 15 | US | 63.55 | 713.02 | 713.02 | 718.88 | 5.86 | 100% |
| 16 | DE | 63.51 | 632.49 | 632.49 | 649.77 | 17.28 | 100% |
| 17 | NL | 63.18 | 605.16 | 605.16 | 629.43 | 24.28 | 100% |
| 18 | DE | 62.96 | 630.98 | 630.98 | 652.14 | 21.16 | 100% |
| 19 | NL | 62.74 | 753.32 | 753.32 | 758.86 | 5.54 | 100% |
| 20 | FI | 62.55 | 648.45 | 648.45 | 669.46 | 21.02 | 100% |
| 21 | DE | 62.25 | 654.25 | 654.25 | 676.39 | 22.14 | 100% |
| 22 | DE | 61.94 | 702.93 | 702.93 | 719.52 | 16.59 | 100% |
| 23 | NL | 58.74 | 586.91 | 586.91 | 658.85 | 71.94 | 100% |
| 24 | FR | 57.52 | 603.98 | 603.98 | 686.55 | 82.57 | 100% |
| 25 | SG | 56.80 | 1136.35 | 1136.35 | 1140.12 | 3.77 | 100% |
| 26 | DE | 56.21 | 314.01 | 314.01 | 749.55 | 435.55 | 100% |
| 27 | NL | 53.60 | 594.79 | 594.79 | 760.94 | 166.15 | 100% |
| 28 | FI | 53.56 | 716.6 | 716.6 | 821.11 | 104.51 | 100% |
| 29 | FI | 52.05 | 713.0 | 713.0 | 849.87 | 136.87 | 100% |
| 30 | DE | 51.55 | 442.38 | 442.38 | 901.97 | 459.59 | 100% |
| 31 | FI | 50.59 | 714.74 | 714.74 | 889.13 | 174.39 | 100% |
| 32 | FI | 46.58 | 708.25 | 708.25 | 1070.27 | 362.01 | 100% |
| 33 | DE | 46.36 | 759.85 | 759.85 | 1075.18 | 315.33 | 100% |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| pourih/verified.txt | 187 | 82 | 32 | 6 | 5 | 6.1% | OK |
| miladtahanian/sub.txt | 190 | 126 | 13 | 5 | 1 | 0.8% | OK |
| R3ZARAHIMI/Original-Configs.txt | 138 | 55 | 12 | 2 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 31 | 10 | 3 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 150 | 58 | 3 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 78 | 23 | 6 | 1 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1519 | 188 | 97 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 873 | 96 | 56 | 8 | 7 | 7.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 6009 | 699 | 24 | 1 | 1 | 0.1% | OK |
| F0rc3Run/proxies.txt | 87 | 3 | 2 | 1 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 272 | 165 | 2 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2351 | 407 | 31 | 0 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 491 | 99 | 17 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 272 | 99 | 6 | 1 | 1 | 1.0% | OK |
| barry-far/Sub4.txt | 432 | 126 | 0 | 0 | 0 | 0.0% | OK |
| 10ium/merged_base64 | 1326 | 402 | 53 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 814 | 180 | 19 | 5 | 2 | 1.1% | OK |
| mheidari98/vless | 8390 | 3988 | 202 | 34 | 16 | 0.4% | OK |
| mehrtat/vless.txt | 68 | 3 | 0 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt