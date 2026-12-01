# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46560165471
- **Date (UTC):** 2026-12-01 02:24
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9180 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9104 configs — **alive:** 681 (533 in allowed countries, 148 in other countries skipped)
- **Gemini-OK:** 288 of 533 (245 Gemini-blocked)
- **Quality rejects:** 178 (jitter=115, dl=31, ka=27, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **238** configs = **238** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 117 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 75 |
| DE 🇩🇪 | 48 |
| US 🇺🇸 | 39 |
| FI 🇫🇮 | 23 |
| SG 🇸🇬 | 15 |
| FR 🇫🇷 | 13 |
| SE 🇸🇪 | 7 |
| TR 🇹🇷 | 6 |
| GB 🇬🇧 | 5 |
| CH 🇨🇭 | 4 |
| AE 🇦🇪 | 2 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 227 | 104 | 62 | 38 |
| 2 | miladtahanian/sub.txt | 358 | 307 | 5 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 117 | 51 | 6 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 46 | 13 | 1 | 0 |
| 5 | MahanKenway/vless.txt | 134 | 64 | 3 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 119 | 25 | 11 | 4 |
| 10 | Au1rxx/v2ray-base64.txt | 1435 | 392 | 72 | 42 |
| 11 | 0xRadikal/configs.txt | 1191 | 276 | 100 | 43 |
| 12 | configs_base64.txt | 5772 | 704 | 37 | 17 |
| 13 | F0rc3Run/proxies.txt | 93 | 4 | 1 | 1 |
| 14 | ermaozi/v2ray.txt | 234 | 121 | 2 | 2 |
| 15 | ninjastrikers/all.txt | 2297 | 363 | 15 | 6 |
| 16 | Farid-Karimi/mixed_iran.txt | 451 | 109 | 1 | 0 |
| 17 | liketolivefree/sub.txt | 110 | 30 | 2 | 2 |
| 18 | roosterkid/V2RAY_BASE64.txt | 46 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 360 | 71 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 233 | 29 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1449 | 501 | 91 | 3 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| 23 | vless.txt | 765 | 206 | 11 | 6 |
| 24 | patterniha/configs.txt | 102 | 60 | 0 | 0 |
| 25 | mheidari98/vless | 8212 | 4066 | 261 | 118 |
| | **TOTAL** | **29725** | **9797** | **681** | **288** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
