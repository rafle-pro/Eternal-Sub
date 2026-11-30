# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46431504637
- **Date (UTC):** 2026-11-30 13:49
- **Duration:** 4 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9333 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9219 configs — **alive:** 337 (241 in allowed countries, 96 in other countries skipped)
- **Gemini-OK:** 159 of 241 (82 Gemini-blocked)
- **Quality rejects:** 99 (jitter=41, ka=29, dl=24, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 4 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **109** configs = **109** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 29 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 45 |
| US 🇺🇸 | 16 |
| DE 🇩🇪 | 16 |
| FI 🇫🇮 | 12 |
| SG 🇸🇬 | 8 |
| CH 🇨🇭 | 3 |
| FR 🇫🇷 | 3 |
| SE 🇸🇪 | 2 |
| TR 🇹🇷 | 2 |
| GB 🇬🇧 | 1 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 305 | 170 | 55 | 30 |
| 2 | miladtahanian/sub.txt | 348 | 306 | 4 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 59 | 7 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 44 | 18 | 2 | 0 |
| 5 | MahanKenway/vless.txt | 153 | 64 | 1 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 93 | 19 | 4 | 2 |
| 10 | Au1rxx/v2ray-base64.txt | 985 | 391 | 55 | 26 |
| 11 | 0xRadikal/configs.txt | 786 | 108 | 31 | 18 |
| 12 | configs_base64.txt | 5793 | 773 | 19 | 4 |
| 13 | F0rc3Run/proxies.txt | 91 | 2 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 234 | 122 | 4 | 2 |
| 15 | ninjastrikers/all.txt | 2271 | 360 | 10 | 5 |
| 16 | Farid-Karimi/mixed_iran.txt | 452 | 130 | 4 | 2 |
| 17 | liketolivefree/sub.txt | 110 | 37 | 7 | 3 |
| 18 | roosterkid/V2RAY_BASE64.txt | 44 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 342 | 74 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 232 | 32 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1467 | 584 | 5 | 3 |
| 22 | Mosifree/Reality | 209 | 43 | 0 | 0 |
| 23 | vless.txt | 855 | 281 | 7 | 4 |
| 24 | patterniha/configs.txt | 282 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8092 | 4070 | 122 | 55 |
| | **TOTAL** | **29091** | **9903** | **337** | **159** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
