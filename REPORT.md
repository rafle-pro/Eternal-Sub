# Github-Gemini — Build Report (v2.6)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/51080159864
- **Date UTC:** 2026-12-22 14:23
- **Duration:** 4.76 min
- **Runtime Budget:** 4.76 / 90.0 min (5.3%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=416, ws_non_443=1230, proto=0, grpc=362, ir_domain=492, xray_incompat=15
- TCP precheck: dropped=470 (reachable endpoints: 2511/2901 in 11.01s)
- Tested: 3840
- Alive: 263
- Allowed country: 147
- Iran alive: 0
- Gemini pass: 26
- Quality fail: 8 (jitter=7, up=1)
- Sustained fail: 0
- Low score reject: 0
- Egress IP dedup: 2
- GreyNoise reject: 1
- Timeouts: 1370 (ping=1367, xray_port=0, singbox_port=0, gemini=3, in-flight=0)
- Core config errors: xray=0, sing-box=0 | Ping conn errors: 2151
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 15 (Gemini: 15, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 594.92 ms
- Median P95: 682.16 ms
- Median jitter: 36.69 ms
- Mean probe success rate: 85.8%
- Mean Gemini quality score: 60.98
- Mean Gemini download speed: 27.61 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2151 |
| PING_TIMEOUT | 1367 |
| OTHER_COUNTRY | 116 |
| GEMINI_BLOCKED | 115 |
| HIGH_JITTER | 59 |
| PASS_GEMINI | 18 |
| GEMINI_QFAIL | 8 |
| GEMINI_NET_ERR_35 | 3 |
| GEMINI_TIMEOUT | 3 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | tls | ws | 443 | 4 |
| vless | reality | tcp | other | 4 |
| vless | reality | tcp | 443 | 4 |
| vless | reality | xhttp | other | 1 |
| vmess | tls | tcp | other | 1 |
| vmess | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | FR | 67.37 | 523.41 | 523.41 | 535.47 | 12.06 | 100% | 74.89 | 62.27 | 8.56 |
| 2 | FR | 70.50 | 433.0 | 433.0 | 444.2 | 11.2 | 100% | 73.05 | 33.26 | 8.92 |
| 3 | NL | 71.02 | 464.35 | 464.35 | 466.91 | 2.57 | 100% | 71.97 | 27.58 | 7.54 |
| 4 | DE | 68.59 | 513.15 | 513.15 | 520.11 | 6.96 | 100% | 70.67 | 28.17 | 6.09 |
| 5 | DE | 65.82 | 513.0 | 513.0 | 537.08 | 24.08 | 100% | 68.98 | 28.06 | 6.87 |
| 6 | CZ | 66.58 | 586.54 | 586.54 | 592.86 | 6.33 | 100% | 68.52 | 24.99 | 6.08 |
| 7 | DE | 60.29 | 652.25 | 652.25 | 690.05 | 37.8 | 100% | 64.44 | 24.10 | 6.17 |
| 8 | NL | 57.12 | 505.32 | 505.32 | 644.02 | 138.7 | 100% | 63.41 | 26.81 | 7.59 |
| 9 | PL | 56.92 | 498.21 | 498.21 | 646.34 | 148.13 | 100% | 63.10 | 26.19 | 3.57 |
| 10 | ES | 60.53 | 683.37 | 683.37 | 713.1 | 29.74 | 100% | 62.59 | 19.14 | 2.66 |
| 11 | DE | 53.71 | 596.94 | 596.94 | 758.56 | 161.62 | 100% | 62.43 | 30.82 | 8.45 |
| 12 | SE | 57.59 | 713.0 | 713.0 | 763.29 | 50.28 | 100% | 61.50 | 20.65 | 5.44 |
| 13 | FR | 54.95 | 457.53 | 457.53 | 704.21 | 246.67 | 100% | 61.47 | 24.77 | 7.61 |
| 14 | NL | 56.34 | 885.91 | 885.91 | 916.93 | 31.02 | 100% | 59.12 | 17.24 | 4.28 |
| 15 | DE | 47.43 | 1381.14 | 1381.14 | 1436.71 | 55.57 | 100% | 55.19 | 20.15 | 4.55 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 28 | 28 | 3 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 72 | 15 | 3 | 0 | 0 | 0.0% | OK |
| rtwo2/top.txt | 578 | 145 | 60 | 4 | 2 | 1.4% | OK |
| pourih/verified.txt | 934 | 62 | 30 | 2 | 0 | 0.0% | OK |
| miladtahanian/sub.txt | 151 | 36 | 2 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 109 | 13 | 2 | 0 | 0 | 0.0% | OK |
| roosterkid/V2RAY_RAW.txt | 39 | 0 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 109 | 44 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 963 | 32 | 16 | 3 | 3 | 9.4% | OK |
| Au1rxx/v2ray-base64.txt | 1616 | 11 | 1 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2186 | 60 | 22 | 5 | 3 | 5.0% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 8639 | 469 | 6 | 1 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 247 | 5 | 5 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 243 | 86 | 1 | 1 | 1 | 1.2% | OK |
| ninjastrikers/all.txt | 2212 | 114 | 2 | 0 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 182 | 17 | 1 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 181 | 56 | 9 | 1 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 427 | 122 | 16 | 0 | 0 | 0.0% | OK |
| mheidari98/vless | 8819 | 4579 | 54 | 8 | 6 | 0.1% | OK |
| hamedcode/vless.txt | 6279 | 294 | 4 | 1 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 637 | 26 | 0 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt