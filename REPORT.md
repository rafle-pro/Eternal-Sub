# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46845513466
- **Date (UTC):** 2026-12-02 08:59
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9217 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9427 configs — **alive:** 537 (420 in allowed countries, 117 in other countries skipped)
- **Gemini-OK:** 149 of 420 (271 Gemini-blocked)
- **Quality rejects:** 80 (dl=36, jitter=25, ka=10, up=9) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **110** configs = **110** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 228 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 37 |
| US 🇺🇸 | 23 |
| DE 🇩🇪 | 19 |
| FR 🇫🇷 | 9 |
| SG 🇸🇬 | 9 |
| FI 🇫🇮 | 8 |
| GB 🇬🇧 | 2 |
| TR 🇹🇷 | 2 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 91 | 42 | 20 |
| 2 | miladtahanian/sub.txt | 190 | 142 | 16 | 8 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 65 | 8 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 40 | 12 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 146 | 71 | 0 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 108 | 45 | 13 | 2 |
| 10 | Au1rxx/v2ray-base64.txt | 1461 | 383 | 74 | 18 |
| 11 | 0xRadikal/configs.txt | 994 | 182 | 75 | 28 |
| 12 | configs_base64.txt | 5997 | 699 | 26 | 5 |
| 13 | F0rc3Run/proxies.txt | 80 | 4 | 2 | 2 |
| 14 | ermaozi/v2ray.txt | 249 | 129 | 0 | 0 |
| 15 | ninjastrikers/all.txt | 2341 | 410 | 26 | 7 |
| 16 | Farid-Karimi/mixed_iran.txt | 567 | 171 | 0 | 0 |
| 17 | liketolivefree/sub.txt | 272 | 153 | 11 | 5 |
| 18 | roosterkid/V2RAY_BASE64.txt | 40 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 358 | 70 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 432 | 140 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1326 | 458 | 77 | 2 |
| 22 | Mosifree/Reality | 209 | 40 | 0 | 0 |
| 23 | vless.txt | 909 | 289 | 12 | 8 |
| 24 | patterniha/configs.txt | 102 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8742 | 4441 | 155 | 42 |
| | **TOTAL** | **30639** | **10255** | **537** | **149** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
