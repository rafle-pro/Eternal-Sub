# Github-Gemini — Build Report (v2.6)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50642691571
- **Date UTC:** 2026-12-20 15:21
- **Duration:** 4.37 min
- **Runtime Budget:** 4.37 / 90.0 min (4.9%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=431, ws_non_443=1021, proto=0, grpc=353, ir_domain=531, xray_incompat=13
- TCP precheck: dropped=477 (reachable endpoints: 2520/2919 in 11.91s)
- Tested: 3699
- Alive: 284
- Allowed country: 175
- Iran alive: 0
- Gemini pass: 32
- Quality fail: 8 (jitter=8)
- Sustained fail: 2 (drop=2)
- Low score reject: 1
- Egress IP dedup: 2
- GreyNoise reject: 0
- Timeouts: 1091 (ping=1088, xray_port=0, singbox_port=0, gemini=3, in-flight=0)
- Core config errors: xray=0, sing-box=0 | Ping conn errors: 2261
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 19 (Gemini: 19, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 584.92 ms
- Median P95: 703.97 ms
- Median jitter: 29.61 ms
- Mean probe success rate: 89.3%
- Mean Gemini quality score: 67.03
- Mean Gemini download speed: 32.53 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 2261 |
| PING_TIMEOUT | 1088 |
| GEMINI_BLOCKED | 132 |
| OTHER_COUNTRY | 109 |
| HIGH_JITTER | 66 |
| PASS_GEMINI | 22 |
| GEMINI_NET_ERR_35 | 8 |
| GEMINI_QFAIL | 8 |
| GEMINI_TIMEOUT | 3 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | other | 7 |
| vmess | tls | tcp | other | 4 |
| vless | reality | xhttp | other | 3 |
| vless | reality | tcp | 443 | 2 |
| vless | tls | tcp | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |
| vmess | tls | xhttp | other | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | FR | 70.70 | 425.05 | 425.05 | 436.74 | 11.69 | 100% | 77.55 | 72.07 | 10.02 |
| 2 | NL | 71.94 | 422.52 | 422.52 | 427.94 | 5.42 | 100% | 73.29 | 30.52 | 7.15 |
| 3 | NL | 71.43 | 441.6 | 441.6 | 446.12 | 4.52 | 100% | 73.15 | 31.20 | 7.82 |
| 4 | DE | 67.62 | 447.58 | 447.58 | 474.02 | 26.44 | 100% | 72.10 | 37.19 | 9.56 |
| 5 | NL | 68.72 | 422.76 | 422.76 | 447.64 | 24.88 | 100% | 71.82 | 32.52 | 8.42 |
| 6 | DE | 69.03 | 456.82 | 456.82 | 471.75 | 14.93 | 100% | 71.45 | 30.14 | 6.25 |
| 7 | DE | 69.95 | 459.66 | 459.66 | 468.69 | 9.03 | 100% | 71.45 | 28.04 | 7.60 |
| 8 | FR | 69.83 | 448.05 | 448.05 | 460.01 | 11.97 | 100% | 70.75 | 25.87 | 7.40 |
| 9 | NO | 69.06 | 502.17 | 502.17 | 508.43 | 6.26 | 100% | 70.54 | 26.70 | 6.71 |
| 10 | NL | 68.87 | 453.87 | 453.87 | 470.42 | 16.56 | 100% | 70.48 | 26.89 | 7.14 |
| 11 | NO | 68.37 | 509.32 | 509.32 | 518.15 | 8.83 | 100% | 70.16 | 26.82 | 6.62 |
| 12 | NL | 68.78 | 503.78 | 503.78 | 511.29 | 7.51 | 100% | 69.84 | 25.00 | 8.04 |
| 13 | FR | 64.87 | 438.83 | 438.83 | 491.74 | 52.91 | 100% | 69.49 | 32.43 | 7.15 |
| 14 | DE | 57.89 | 545.31 | 545.31 | 646.76 | 101.45 | 100% | 68.84 | 57.86 | 8.09 |
| 15 | TR | 67.45 | 566.15 | 566.15 | 570.87 | 4.71 | 100% | 68.81 | 24.30 | 6.07 |
| 16 | DE | 65.38 | 481.53 | 481.53 | 516.54 | 35.0 | 100% | 68.21 | 26.31 | 7.47 |
| 17 | FR | 63.68 | 445.82 | 445.82 | 509.05 | 63.23 | 100% | 67.74 | 28.20 | 7.82 |
| 18 | NL | 58.93 | 508.91 | 508.91 | 610.35 | 101.44 | 100% | 66.14 | 33.40 | 1.79 |
| 19 | ES | 61.05 | 628.19 | 628.19 | 664.59 | 36.4 | 100% | 64.39 | 22.68 | 5.45 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 24 | 24 | 0 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 67 | 20 | 3 | 0 | 0 | 0.0% | OK |
| rtwo2/top.txt | 552 | 150 | 57 | 4 | 2 | 1.3% | OK |
| pourih/verified.txt | 875 | 54 | 31 | 2 | 1 | 1.9% | OK |
| miladtahanian/sub.txt | 199 | 69 | 4 | 1 | 1 | 1.4% | OK |
| R3ZARAHIMI/Original-Configs.txt | 133 | 24 | 5 | 1 | 1 | 4.2% | OK |
| roosterkid/V2RAY_RAW.txt | 50 | 1 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 128 | 61 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 565 | 13 | 5 | 2 | 1 | 7.7% | OK |
| Au1rxx/v2ray-base64.txt | 1648 | 26 | 5 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 1934 | 57 | 28 | 7 | 4 | 7.0% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7951 | 579 | 14 | 2 | 2 | 0.3% | OK |
| F0rc3Run/proxies.txt | 222 | 1 | 1 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 229 | 83 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2249 | 201 | 7 | 1 | 1 | 0.5% | OK |
| Farid-Karimi/mixed_iran.txt | 283 | 32 | 2 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 361 | 64 | 4 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 533 | 118 | 6 | 0 | 0 | 0.0% | OK |
| mheidari98/vless | 8128 | 4071 | 72 | 8 | 5 | 0.1% | OK |
| hamedcode/vless.txt | 6087 | 250 | 7 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 627 | 33 | 4 | 1 | 0.2% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt