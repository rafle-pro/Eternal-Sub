# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46610795972
- **Date (UTC):** 2026-12-01 08:56
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9149 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9104 configs — **alive:** 564 (439 in allowed countries, 125 in other countries skipped)
- **Gemini-OK:** 214 of 439 (225 Gemini-blocked)
- **Quality rejects:** 118 (jitter=53, dl=47, ka=12, up=6) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 3 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **149** configs = **149** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 169 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 45 |
| US 🇺🇸 | 29 |
| DE 🇩🇪 | 29 |
| FI 🇫🇮 | 13 |
| SG 🇸🇬 | 12 |
| FR 🇫🇷 | 8 |
| GB 🇬🇧 | 4 |
| CH 🇨🇭 | 4 |
| SE 🇸🇪 | 2 |
| AU 🇦🇺 | 1 |
| AE 🇦🇪 | 1 |
| TR 🇹🇷 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 227 | 104 | 59 | 36 |
| 2 | miladtahanian/sub.txt | 155 | 125 | 4 | 1 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 140 | 69 | 14 | 6 |
| 4 | roosterkid/V2RAY_RAW.txt | 38 | 15 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 134 | 68 | 3 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 166 | 67 | 14 | 3 |
| 10 | Au1rxx/v2ray-base64.txt | 1529 | 495 | 66 | 36 |
| 11 | 0xRadikal/configs.txt | 981 | 180 | 68 | 35 |
| 12 | configs_base64.txt | 5888 | 499 | 14 | 2 |
| 13 | F0rc3Run/proxies.txt | 80 | 4 | 2 | 2 |
| 14 | ermaozi/v2ray.txt | 234 | 120 | 1 | 1 |
| 15 | ninjastrikers/all.txt | 2297 | 409 | 16 | 5 |
| 16 | Farid-Karimi/mixed_iran.txt | 451 | 131 | 4 | 1 |
| 17 | liketolivefree/sub.txt | 110 | 36 | 4 | 3 |
| 18 | roosterkid/V2RAY_BASE64.txt | 38 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 360 | 71 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 233 | 29 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1449 | 517 | 93 | 5 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| 23 | vless.txt | 1029 | 601 | 15 | 9 |
| 24 | patterniha/configs.txt | 102 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8212 | 3970 | 187 | 68 |
| | **TOTAL** | **29827** | **9811** | **564** | **214** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
