# Github-Gemini — Build Report (v2.5)

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/50625788891
- **Date UTC:** 2026-12-20 12:40
- **Duration:** 5.38 min
- **Runtime Budget:** 5.38 / 90.0 min (6.0%) — WITHIN BUDGET

## Funnel

- Pre-filtered: unsupported=437, ws_non_443=1387, proto=0, grpc=393
- TCP precheck: dropped=564 (reachable endpoints: 2994/3470 in 13.77s)
- Tested: 4764
- Alive: 287
- Allowed country: 183
- Iran alive: 0
- Gemini pass: 38
- Quality fail: 9 (dl=2, jitter=6, up=1)
- Sustained fail: 2 (drop=2)
- Low score reject: 1
- Egress IP dedup: 4
- GreyNoise reject: 0
- Timeouts: 1236 (ping=1234, xray_port=0, singbox_port=0, gemini=2, in-flight=0)
- Core config errors: xray=103, sing-box=0 | Ping conn errors: 3066
- Cancelled: 0 (unsubmitted after deadline: 0)
- Final subscription: 22 (Gemini: 22, Iran: 0, Alive-only: 0)

## Latency and stability

- Median ping: 730.66 ms
- Median P95: 852.5 ms
- Median jitter: 40.4 ms
- Mean probe success rate: 87.1%
- Mean Gemini quality score: 60.04
- Mean Gemini download speed: 23.43 Mbps

## Failure and status breakdown

| Status | Count |
|---|---:|
| PING_CONN_ERROR | 3066 |
| PING_TIMEOUT | 1234 |
| GEMINI_BLOCKED | 140 |
| OTHER_COUNTRY | 104 |
| XRAY_CONFIG_ERROR | 103 |
| HIGH_JITTER | 74 |
| PASS_GEMINI | 27 |
| GEMINI_QFAIL | 9 |
| GEMINI_NET_ERR_35 | 3 |
| GEMINI_SUSTAIN_FAIL | 2 |
| GEMINI_TIMEOUT | 2 |

## Top core startup errors

| Error | Count |
|---|---:|
| ed to "pinnedPeerCertSha256"(pcs) and "verifyPeerCertByName"(vcn). Please update your config(s) according to release note and documentation. | 88 |
| infra/conf: failed to build stream settings for outbound detour > infra/conf: REALITY only supports RAW, XHTTP and gRPC for now. | 13 |
|  config with tag proxy > infra/conf: vless without TLS or other encryption is prohibited unless the server address is a private IP or domain | 2 |

## Final subscription profile breakdown

| Protocol | Security | Network | Port | Count |
|---|---|---|---|---:|
| vless | reality | tcp | other | 8 |
| vmess | tls | tcp | other | 4 |
| vless | reality | tcp | 443 | 4 |
| vless | reality | xhttp | other | 2 |
| vmess | tls | xhttp | other | 1 |
| vless | tls | tcp | 443 | 1 |
| vless | reality | xhttp | 443 | 1 |
| vless | tls | xhttp | 443 | 1 |

## Gemini nodes ranking

| Rank | Country | Score | Ping | Median | P95 | Jitter | Success | RankScore | DL (Mbps) | UP (Mbps) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | NL | 62.64 | 725.87 | 725.87 | 735.15 | 9.28 | 100% | 70.26 | 44.60 | 4.00 |
| 2 | DE | 58.07 | 716.14 | 716.14 | 760.94 | 44.81 | 100% | 67.64 | 45.54 | 6.33 |
| 3 | NL | 66.45 | 605.35 | 605.35 | 609.67 | 4.32 | 100% | 67.26 | 21.71 | 5.72 |
| 4 | GB | 65.78 | 605.82 | 605.82 | 613.64 | 7.82 | 100% | 66.94 | 21.92 | 5.17 |
| 5 | NL | 63.81 | 635.45 | 635.45 | 650.35 | 14.9 | 100% | 65.92 | 22.34 | 5.06 |
| 6 | FR | 65.23 | 604.82 | 604.82 | 615.91 | 11.08 | 100% | 65.87 | 20.15 | 5.65 |
| 7 | DE | 61.12 | 618.22 | 618.22 | 656.15 | 37.94 | 100% | 65.86 | 27.01 | 8.47 |
| 8 | FI | 62.76 | 673.94 | 673.94 | 689.56 | 15.62 | 100% | 64.86 | 21.25 | 5.21 |
| 9 | GB | 63.16 | 684.07 | 684.07 | 695.79 | 11.72 | 100% | 64.45 | 19.74 | 5.25 |
| 10 | NL | 64.32 | 636.81 | 636.81 | 648.44 | 11.63 | 100% | 64.43 | 18.25 | 5.25 |
| 11 | NL | 60.42 | 682.33 | 682.33 | 713.15 | 30.82 | 100% | 63.44 | 21.22 | 1.42 |
| 12 | NL | 61.44 | 664.33 | 664.33 | 690.56 | 26.23 | 100% | 63.26 | 19.41 | 5.14 |
| 13 | NL | 50.70 | 722.21 | 722.21 | 889.07 | 166.85 | 100% | 62.71 | 41.85 | 5.50 |
| 14 | TR | 60.64 | 743.03 | 743.03 | 762.42 | 19.39 | 100% | 62.39 | 18.58 | 4.67 |
| 15 | DE | 57.97 | 627.55 | 627.55 | 696.13 | 68.58 | 100% | 61.90 | 21.05 | 5.41 |
| 16 | NL | 56.76 | 607.78 | 607.78 | 700.49 | 92.7 | 100% | 61.65 | 22.23 | 5.99 |
| 17 | NL | 58.45 | 658.0 | 658.0 | 712.35 | 54.35 | 100% | 61.31 | 19.06 | 5.30 |
| 18 | ES | 59.28 | 809.95 | 809.95 | 829.42 | 19.48 | 100% | 60.99 | 17.44 | 4.23 |
| 19 | DE | 57.12 | 832.78 | 832.78 | 865.17 | 32.39 | 100% | 60.55 | 19.16 | 5.40 |
| 20 | ES | 51.94 | 630.43 | 630.43 | 820.05 | 189.62 | 100% | 59.96 | 25.70 | 8.91 |
| 21 | DE | 54.00 | 893.77 | 893.77 | 945.34 | 51.57 | 100% | 59.00 | 19.86 | 4.82 |
| 22 | DE | 58.90 | 647.25 | 647.25 | 699.62 | 52.37 | 100% | 52.42 | 7.45 | 1.47 |

## Per-subscription statistics

| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| 0xRadikal/anytls.txt | 1 | 1 | 0 | 0 | 0 | 0.0% | OK |
| wiki/anytls.txt | 31 | 31 | 1 | 0 | 0 | 0.0% | OK |
| hamedcode/top100.txt | 67 | 20 | 3 | 0 | 0 | 0.0% | OK |
| rtwo2/top.txt | 561 | 160 | 59 | 7 | 4 | 2.5% | OK |
| pourih/verified.txt | 1181 | 371 | 32 | 5 | 1 | 0.3% | OK |
| miladtahanian/sub.txt | 199 | 67 | 9 | 2 | 1 | 1.5% | OK |
| R3ZARAHIMI/Original-Configs.txt | 132 | 24 | 4 | 1 | 1 | 4.2% | OK |
| roosterkid/V2RAY_RAW.txt | 62 | 1 | 0 | 0 | 0 | 0.0% | OK |
| MahanKenway/vless.txt | 129 | 61 | 1 | 0 | 0 | 0.0% | OK |
| luckylukam/configs_tested.txt | 125 | 63 | 0 | 0 | 0 | 0.0% | OK |
| iampedii/base64.txt | 582 | 19 | 5 | 0 | 0 | 0.0% | OK |
| Au1rxx/v2ray-base64.txt | 1667 | 25 | 6 | 0 | 0 | 0.0% | OK |
| 0xRadikal/configs.txt | 2169 | 53 | 29 | 7 | 6 | 11.3% | OK |
| cdn.jsdelivr.net/configs_base64.txt | 7982 | 529 | 3 | 1 | 1 | 0.2% | OK |
| F0rc3Run/proxies.txt | 222 | 2 | 2 | 0 | 0 | 0.0% | OK |
| ermaozi/v2ray.txt | 229 | 85 | 1 | 0 | 0 | 0.0% | OK |
| ninjastrikers/all.txt | 2270 | 207 | 7 | 0 | 0 | 0.0% | OK |
| Farid-Karimi/mixed_iran.txt | 283 | 29 | 5 | 1 | 1 | 3.4% | OK |
| liketolivefree/sub.txt | 361 | 69 | 6 | 1 | 1 | 1.4% | OK |
| 10ium/merged_base64 | 1467 | 543 | 4 | 0 | 0 | 0.0% | OK |
| radarhub.top/vless.txt | 533 | 121 | 13 | 0 | 0 | 0.0% | OK |
| mheidari98/vless | 8714 | 4224 | 66 | 12 | 6 | 0.1% | OK |
| mehrtat/vless.txt | 88 | 0 | 0 | 0 | 0 | 0.0% | OK |
| hamedcode/vless.txt | 6087 | 228 | 6 | 0 | 0 | 0.0% | OK |
| sakha1370/all_valid_proxies.txt | 4721 | 612 | 25 | 1 | 0 | 0.0% | OK |

## Status

Quality score is an engineering ranking metric, not a guarantee of application performance.

Subscription: https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt