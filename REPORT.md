# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46737728562
- **Date (UTC):** 2026-12-01 20:32
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9204 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9418 configs — **alive:** 547 (442 in allowed countries, 105 in other countries skipped)
- **Gemini-OK:** 175 of 442 (267 Gemini-blocked)
- **Quality rejects:** 111 (dl=55, jitter=31, ka=13, up=12) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 5 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **121** configs = **121** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 205 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 39 |
| US 🇺🇸 | 30 |
| DE 🇩🇪 | 17 |
| FR 🇫🇷 | 9 |
| FI 🇫🇮 | 9 |
| SG 🇸🇬 | 8 |
| GB 🇬🇧 | 4 |
| CH 🇨🇭 | 3 |
| AU 🇦🇺 | 1 |
| TR 🇹🇷 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 91 | 47 | 21 |
| 2 | miladtahanian/sub.txt | 155 | 126 | 2 | 1 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 140 | 67 | 12 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 23 | 14 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 146 | 66 | 3 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 106 | 23 | 7 | 4 |
| 10 | Au1rxx/v2ray-base64.txt | 1492 | 460 | 93 | 32 |
| 11 | 0xRadikal/configs.txt | 1070 | 271 | 80 | 31 |
| 12 | configs_base64.txt | 5987 | 587 | 36 | 5 |
| 13 | F0rc3Run/proxies.txt | 80 | 4 | 2 | 2 |
| 14 | ermaozi/v2ray.txt | 240 | 120 | 12 | 8 |
| 15 | ninjastrikers/all.txt | 2341 | 357 | 26 | 7 |
| 16 | Farid-Karimi/mixed_iran.txt | 567 | 169 | 2 | 0 |
| 17 | liketolivefree/sub.txt | 272 | 158 | 19 | 13 |
| 18 | roosterkid/V2RAY_BASE64.txt | 23 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 358 | 70 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 349 | 105 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1449 | 537 | 82 | 5 |
| 22 | Mosifree/Reality | 209 | 40 | 0 | 0 |
| 23 | vless.txt | 1029 | 592 | 9 | 1 |
| 24 | patterniha/configs.txt | 102 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8212 | 4084 | 115 | 41 |
| | **TOTAL** | **30288** | **10201** | **547** | **175** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
