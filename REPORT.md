# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46364723399
- **Date (UTC):** 2026-11-30 06:17
- **Duration:** 4 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9356 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 8982 configs — **alive:** 323 (247 in allowed countries, 76 in other countries skipped)
- **Gemini-OK:** 169 of 247 (78 Gemini-blocked)
- **Quality rejects:** 64 (jitter=30, dl=17, ka=10, up=7) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **130** configs = **130** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 51 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 44 |
| US 🇺🇸 | 27 |
| DE 🇩🇪 | 20 |
| FI 🇫🇮 | 15 |
| SG 🇸🇬 | 8 |
| CH 🇨🇭 | 4 |
| SE 🇸🇪 | 4 |
| FR 🇫🇷 | 3 |
| TR 🇹🇷 | 2 |
| GB 🇬🇧 | 1 |
| AU 🇦🇺 | 1 |
| CA 🇨🇦 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 289 | 147 | 54 | 38 |
| 2 | miladtahanian/sub.txt | 348 | 308 | 5 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 58 | 11 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 41 | 16 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 157 | 64 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 132 | 61 | 8 | 4 |
| 10 | Au1rxx/v2ray-base64.txt | 1446 | 420 | 22 | 15 |
| 11 | 0xRadikal/configs.txt | 808 | 191 | 64 | 27 |
| 12 | configs_base64.txt | 5793 | 469 | 12 | 2 |
| 13 | F0rc3Run/proxies.txt | 91 | 3 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 224 | 113 | 5 | 0 |
| 15 | ninjastrikers/all.txt | 2242 | 369 | 8 | 4 |
| 16 | Farid-Karimi/mixed_iran.txt | 452 | 121 | 2 | 1 |
| 17 | liketolivefree/sub.txt | 156 | 88 | 0 | 0 |
| 18 | roosterkid/V2RAY_BASE64.txt | 41 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 348 | 73 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 234 | 32 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1467 | 582 | 5 | 4 |
| 22 | Mosifree/Reality | 209 | 42 | 0 | 0 |
| 23 | vless.txt | 855 | 270 | 15 | 6 |
| 24 | patterniha/configs.txt | 282 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 7956 | 3915 | 110 | 61 |
| | **TOTAL** | **29474** | **9602** | **323** | **169** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
