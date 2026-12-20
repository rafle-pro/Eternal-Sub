# Github-Gemini — Build Report (v2.5)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50595185371
- **Date UTC:** 2026-12-20 07:18
- **Duration:** 5.34 min
- **Runtime Budget:** 5.34 / 90.0 min (5.9%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=434, ws_non_443=1367, proto=0, grpc=394
- TCP precheck: dropped=546 (reachable endpoints: 2953/3410 in 12.16s)
- Tested: 4752
- Alive: 390
- Allowed country: 269
- Iran alive: 0
- Gemini pass: 49
- Quality fail: 8 (jitter=5, ka=3)
- Sustained fail: 1 (drop=1)
- Low score reject: 0
- Egress IP dedup: 10
- GreyNoise reject: 0
- Timeouts: 1134 (ping=1128, xray_port=0, singbox_port=0, gemini=6, in-flight=0)
- Core config errors: xray=94, sing-box=0 | Ping conn errors: 3039
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 30 (Gemini: 30, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 568.72 ms
- Median P95: 658.95 ms
- Median jitter: 39.0 ms
- Mean probe success rate: 89.4%
- Mean Gemini quality score: 67.63
- Mean Gemini download speed: 35.54 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3039 |
| PING_TIMEOUT | 1128 |
| GEMINI_BLOCKED | 203 |
| OTHER_COUNTRY | 121 |
| HIGH_JITTER | 101 |
| XRAY_CONFIG_ERROR | 94 |
| PASS_GEMINI | 40 |
| GEMINI_NET_ERR_35 | 11 |
| GEMINI_QFAIL | 8 |
| GEMINI_TIMEOUT | 6 |
| GEMINI_SUSTAIN_FAIL | 1 |

## Top core startup errors

| Error | Count |
|---|---:|
| ed to "pinnedPeerCertSha256"(pcs) and "verifyPeerCertByName"(vcn). Please update your config(s) according to release note and documentation. | 79 |
| infra/conf: failed to build stream settings for outbound detour > infra/conf: REALITY only supports RAW, XHTTP and gRPC for now. | 13 |
|  config with tag proxy > infra/conf: vless without TLS or other encryption is prohibited unless the server address is a private IP or domain | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | 443 | 10 |
| vmess | tls | tcp | other | 5 |
| vless | reality | tcp | other | 5 |
| vless | reality | xhttp | other | 3 |
| vless | reality | xhttp | 443 | 2 |
| vless | tls | tcp | 443 | 2 |
| vless | tls | ws | 443 | 1 |
| vless | tls | xhttp | other | 1 |
| vless | tls | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | FR | 71.78 | 373.32 | 373.32 | 390.41 | 17.09 | 100% | 78.79 | 83.52 | 6.29 |
| 2 | GB | 74.90 | 351.94 | 351.94 | 356.49 | 4.54 | 100% | 76.73 | 38.70 | 8.95 |
| 3 | DE | 73.75 | 374.79 | 374.79 | 380.38 | 5.58 | 100% | 76.70 | 43.00 | 15.12 |
| 4 | GB | 74.11 | 365.79 | 365.79 | 371.42 | 5.64 | 100% | 76.13 | 37.97 | 8.10 |
| 5 | NL | 70.33 | 395.79 | 395.79 | 416.56 | 20.77 | 100% | 75.60 | 50.67 | 14.80 |
| 6 | NL | 68.67 | 437.82 | 437.82 | 459.28 | 21.47 | 100% | 75.49 | 59.97 | 3.02 |
| 7 | GB | 73.03 | 357.79 | 357.79 | 371.15 | 13.37 | 100% | 75.36 | 37.28 | 9.51 |
| 8 | NL | 73.10 | 392.03 | 392.03 | 397.43 | 5.41 | 100% | 75.17 | 36.01 | 9.07 |
| 9 | NL | 72.50 | 387.29 | 387.29 | 396.88 | 9.6 | 100% | 74.94 | 36.71 | 9.26 |
| 10 | NL | 72.64 | 379.63 | 379.63 | 390.14 | 10.51 | 100% | 74.73 | 35.17 | 9.09 |
| 11 | GB | 71.21 | 419.22 | 419.22 | 429.23 | 10.01 | 100% | 73.13 | 31.70 | 8.71 |
| 12 | NL | 70.26 | 445.98 | 445.98 | 455.91 | 9.93 | 100% | 72.85 | 32.99 | 8.13 |
| 13 | DE | 69.82 | 389.63 | 389.63 | 415.5 | 25.87 | 100% | 72.40 | 32.15 | 6.93 |
| 14 | NL | 69.13 | 507.93 | 507.93 | 512.9 | 4.98 | 100% | 72.08 | 32.58 | 7.30 |
| 15 | NL | 66.95 | 445.7 | 445.7 | 477.69 | 31.99 | 100% | 72.01 | 38.99 | 10.08 |
| 16 | DE | 68.54 | 442.62 | 442.62 | 463.83 | 21.21 | 100% | 71.68 | 32.37 | 7.77 |
| 17 | CH | 71.07 | 467.41 | 467.41 | 469.27 | 1.86 | 100% | 69.86 | 21.29 | 4.65 |
| 18 | TR | 67.90 | 531.9 | 531.9 | 539.51 | 7.61 | 100% | 69.52 | 25.64 | 6.62 |
| 19 | PL | 66.47 | 623.62 | 623.62 | 625.47 | 1.85 | 100% | 69.39 | 28.13 | 7.02 |
| 20 | DE | 59.99 | 478.2 | 478.2 | 577.59 | 99.39 | 100% | 69.03 | 47.43 | 10.08 |
| 21 | NL | 64.00 | 495.19 | 495.19 | 538.44 | 43.25 | 100% | 68.91 | 32.17 | 6.84 |
| 22 | RO | 65.69 | 545.22 | 545.22 | 563.67 | 18.45 | 100% | 68.52 | 26.71 | 5.63 |
| 23 | DE | 65.17 | 575.95 | 575.95 | 592.15 | 16.2 | 100% | 68.40 | 27.36 | 7.25 |
| 24 | PL | 64.06 | 444.13 | 444.13 | 503.68 | 59.55 | 100% | 68.07 | 28.58 | 7.34 |
| 25 | TR | 64.76 | 588.5 | 588.5 | 605.1 | 16.6 | 100% | 67.26 | 24.48 | 6.14 |
| 26 | ES | 63.57 | 530.49 | 530.49 | 568.05 | 37.56 | 100% | 67.07 | 26.13 | 6.57 |
| 27 | FI | 62.08 | 440.41 | 440.41 | 526.63 | 86.22 | 100% | 65.68 | 24.57 | 7.97 |
| 28 | TR | 60.77 | 600.53 | 600.53 | 645.79 | 45.26 | 100% | 65.17 | 25.43 | 5.29 |
| 29 | FI | 56.92 | 450.85 | 450.85 | 637.59 | 186.74 | 100% | 64.78 | 32.67 | 6.51 |
| 30 | ES | 55.85 | 515.57 | 515.57 | 677.79 | 162.22 | 100% | 64.76 | 35.69 | 11.07 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 0 | 0 | 0 | 0 | 0 | 0.0% | HTTP 404 |
| wiki/anytls.txt | 30 | 30 | 1 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 81 | 27 | 10 | 2 | 1 | 3.7% | OK |
| rtwo2/top.txt | 580 | 158 | 74 | 11 | 8 | 5.1% | OK |
| pourih/verified.txt | 749 | 62 | 22 | 4 | 4 | 6.5% | OK |
| miladtahanian/sub.txt | 220 | 66 | 6 | 0 | 0 | 0.0% | OK |
| R3ZARAHIMI/Original-Configs.txt | 129 | 34 | 7 | 2 | 2 | 5.9% | OK |
| roosterkid/V2RAY_RAW.txt | 67 | 1 | 1 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 128 | 59 | 2 | 1 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 434 | 35 | 5 | 1 | 1 | 2.9% | OK |
| Au1rxx/v2ray-base64.txt | 1667 | 21 | 7 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2097 | 77 | 43 | 7 | 3 | 3.9% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7912 | 517 | 5 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 302 | 2 | 1 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 259 | 85 | 0 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2270 | 192 | 5 | 0 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 283 | 33 | 5 | 1 | 1 | 3.0% | OK |
| liketolivefree/sub.txt | 361 | 64 | 7 | 2 | 1 | 1.6% | OK |
| 10ium/merged_base64 | 1467 | 541 | 6 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 1400 | 704 | 43 | 1 | 0 | 0.0% | OK |
| mheidari98/vless | 8714 | 3909 | 99 | 14 | 8 | 0.2% | OK |
| mehrtat/vless.txt | 77 | 0 | 0 | 0 | 0 | 0.0% | OK |
| hamedcode/vless.txt | 6332 | 205 | 6 | 1 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 608 | 35 | 1 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt