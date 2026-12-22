# Github-Gemini — Build Report (v2.6)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50938295307
- **Date UTC:** 2026-12-22 00:52
- **Duration:** 5.21 min
- **Runtime Budget:** 5.21 / 90.0 min (5.8%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=406, ws_non_443=887, proto=0, grpc=333, ir_domain=517, xray_incompat=13
- TCP precheck: dropped=432 (reachable endpoints: 2473/2840 in 16.15s)
- Tested: 3613
- Alive: 590
- Allowed country: 363
- Iran alive: 0
- Gemini pass: 67
- Quality fail: 19 (dl=4, jitter=7, ka=8)
- Sustained fail: 2 (drop=2)
- Low score reject: 0
- Egress IP dedup: 9
- GreyNoise reject: 0
- Timeouts: 1044 (ping=1040, xray_port=0, singbox_port=0, gemini=4, in-flight=0)
- Core config errors: xray=0, sing-box=0 | Ping conn errors: 1777
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 37 (Gemini: 37, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 614.02 ms
- Median P95: 725.83 ms
- Median jitter: 56.19 ms
- Mean probe success rate: 94.2%
- Mean Gemini quality score: 65.02
- Mean Gemini download speed: 29.28 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 1777 |
| PING_TIMEOUT | 1040 |
| GEMINI_BLOCKED | 284 |
| OTHER_COUNTRY | 227 |
| HIGH_JITTER | 206 |
| PASS_GEMINI | 46 |
| GEMINI_QFAIL | 19 |
| GEMINI_NET_ERR_35 | 8 |
| GEMINI_TIMEOUT | 4 |
| GEMINI_SUSTAIN_FAIL | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 17 |
| vless | reality | tcp | other | 5 |
| vmess | tls | tcp | other | 4 |
| vless | reality | xhttp | 443 | 3 |
| vless | tls | tcp | 443 | 3 |
| vless | tls | ws | 443 | 2 |
| vmess | tls | xhttp | other | 1 |
| vless | tls | tcp | other | 1 |
| vless | tls | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | NL | 70.80 | 434.23 | 434.23 | 443.48 | 9.24 | 100% | 77.48 | 70.07 | 9.93 |
| 2 | GB | 72.13 | 386.99 | 386.99 | 398.76 | 11.77 | 100% | 74.44 | 35.24 | 7.60 |
| 3 | NL | 71.95 | 414.27 | 414.27 | 421.24 | 6.98 | 100% | 74.01 | 33.66 | 8.20 |
| 4 | GB | 71.37 | 390.92 | 390.92 | 406.23 | 15.31 | 100% | 73.65 | 33.61 | 9.24 |
| 5 | DE | 65.36 | 532.99 | 532.99 | 556.04 | 23.05 | 100% | 73.56 | 60.68 | 8.35 |
| 6 | NL | 71.61 | 427.09 | 427.09 | 433.34 | 6.25 | 100% | 73.49 | 32.20 | 8.17 |
| 7 | NL | 70.74 | 416.53 | 416.53 | 429.8 | 13.27 | 100% | 73.03 | 32.49 | 8.46 |
| 8 | NL | 70.27 | 436.72 | 436.72 | 448.43 | 11.71 | 100% | 72.31 | 30.61 | 7.62 |
| 9 | DE | 69.16 | 474.63 | 474.63 | 485.24 | 10.61 | 100% | 71.64 | 30.60 | 7.75 |
| 10 | DE | 69.28 | 444.32 | 444.32 | 460.37 | 16.04 | 100% | 71.47 | 29.61 | 6.90 |
| 11 | DE | 68.09 | 483.02 | 483.02 | 498.36 | 15.35 | 100% | 71.28 | 31.76 | 8.12 |
| 12 | DE | 68.63 | 431.53 | 431.53 | 454.82 | 23.29 | 100% | 70.80 | 28.53 | 8.23 |
| 13 | ES | 68.63 | 543.56 | 543.56 | 545.57 | 2.01 | 100% | 69.82 | 25.22 | 6.43 |
| 14 | DE | 66.51 | 485.9 | 485.9 | 511.13 | 25.23 | 100% | 69.40 | 28.07 | 7.74 |
| 15 | CZ | 66.74 | 529.27 | 529.27 | 544.05 | 14.78 | 100% | 69.05 | 26.40 | 5.92 |
| 16 | FI | 67.51 | 543.75 | 543.75 | 551.56 | 7.81 | 100% | 68.88 | 24.40 | 6.31 |
| 17 | DE | 65.50 | 494.85 | 494.85 | 525.53 | 30.69 | 100% | 68.80 | 28.10 | 7.21 |
| 18 | FI | 65.70 | 541.88 | 541.88 | 560.88 | 19.0 | 100% | 68.56 | 26.82 | 6.57 |
| 19 | DE | 63.52 | 452.23 | 452.23 | 514.79 | 62.56 | 100% | 68.48 | 31.53 | 6.58 |
| 20 | SE | 66.46 | 522.18 | 522.18 | 540.05 | 17.87 | 100% | 68.35 | 24.70 | 6.80 |
| 21 | RO | 66.39 | 615.14 | 615.14 | 618.48 | 3.34 | 100% | 67.94 | 23.62 | 3.99 |
| 22 | NL | 67.70 | 461.98 | 461.98 | 484.42 | 22.43 | 100% | 67.83 | 21.27 | 7.26 |
| 23 | SE | 65.53 | 601.64 | 601.64 | 611.5 | 9.85 | 100% | 67.67 | 24.34 | 6.28 |
| 24 | ES | 66.42 | 588.58 | 588.58 | 595.42 | 6.84 | 100% | 67.59 | 22.62 | 5.32 |
| 25 | PL | 59.42 | 720.76 | 720.76 | 752.73 | 31.96 | 100% | 67.19 | 37.27 | 13.91 |
| 26 | FR | 61.56 | 432.9 | 432.9 | 530.98 | 98.09 | 100% | 66.83 | 29.60 | 6.43 |
| 27 | FI | 64.80 | 657.93 | 657.93 | 663.97 | 6.03 | 100% | 66.76 | 23.00 | 5.71 |
| 28 | ES | 58.59 | 515.48 | 515.48 | 619.52 | 104.04 | 100% | 66.60 | 36.74 | 9.70 |
| 29 | NL | 61.92 | 578.96 | 578.96 | 618.92 | 39.97 | 100% | 66.60 | 27.92 | 6.85 |
| 30 | DE | 58.95 | 484.39 | 484.39 | 598.68 | 114.29 | 100% | 65.69 | 31.33 | 7.52 |
| 31 | DE | 61.31 | 653.91 | 653.91 | 683.03 | 29.12 | 100% | 65.66 | 25.96 | 7.17 |
| 32 | FR | 58.60 | 467.28 | 467.28 | 599.14 | 131.87 | 100% | 65.49 | 31.35 | 7.77 |
| 33 | SE | 62.12 | 683.51 | 683.51 | 701.82 | 18.31 | 100% | 65.01 | 22.63 | 5.74 |
| 34 | NL | 70.53 | 458.09 | 458.09 | 464.25 | 6.17 | 100% | 58.44 | 6.75 | 8.08 |
| 35 | PL | 56.40 | 771.74 | 771.74 | 821.71 | 49.97 | 100% | 57.17 | 14.00 | 4.12 |
| 36 | TR | 49.04 | 828.39 | 828.39 | 985.26 | 156.87 | 100% | 56.65 | 21.31 | 3.40 |
| 37 | FI | 46.62 | 817.36 | 817.36 | 1066.86 | 249.5 | 100% | 54.26 | 19.17 | 4.36 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 1 | 1 | 0 | 0 | 0 | 0.0% | OK |
| wiki/anytls.txt | 28 | 28 | 1 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 68 | 19 | 3 | 1 | 0 | 0.0% | OK |
| rtwo2/top.txt | 610 | 167 | 87 | 12 | 9 | 5.4% | OK |
| pourih/verified.txt | 972 | 84 | 49 | 4 | 2 | 2.4% | OK |
| miladtahanian/sub.txt | 154 | 28 | 6 | 1 | 1 | 3.6% | OK |
| R3ZARAHIMI/Original-Configs.txt | 127 | 11 | 2 | 1 | 1 | 9.1% | OK |
| roosterkid/V2RAY_RAW.txt | 47 | 2 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 113 | 45 | 2 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 684 | 47 | 22 | 5 | 3 | 6.4% | OK |
| Au1rxx/v2ray-base64.txt | 1625 | 21 | 4 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2378 | 89 | 44 | 7 | 6 | 6.7% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 8428 | 439 | 5 | 0 | 0 | 0.0% | OK |
| F0rc3Run/proxies.txt | 368 | 3 | 3 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 243 | 82 | 8 | 1 | 1 | 1.2% | OK |
| ninjastrikers/all.txt | 2234 | 162 | 11 | 1 | 1 | 0.6% | OK |
| Farid-Karimi/mixed_iran.txt | 361 | 39 | 5 | 0 | 0 | 0.0% | OK |
| liketolivefree/sub.txt | 181 | 44 | 13 | 4 | 1 | 2.3% | OK |
| radarhub.top/vless.txt | 559 | 69 | 16 | 2 | 0 | 0.0% | OK |
| mheidari98/vless | 7797 | 3969 | 255 | 25 | 10 | 0.3% | OK |
| hamedcode/vless.txt | 5954 | 231 | 9 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 621 | 45 | 3 | 2 | 0.3% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt