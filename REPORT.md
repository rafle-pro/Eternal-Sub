# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46495606876
- **Date (UTC):** 2026-11-30 19:33
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9063 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9017 configs — **alive:** 292 (210 in allowed countries, 82 in other countries skipped)
- **Gemini-OK:** 134 of 210 (76 Gemini-blocked)
- **Quality rejects:** 90 (ka=33, jitter=24, dl=23, up=10) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 3 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **84** configs = **84** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 33 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 29 |
| US 🇺🇸 | 20 |
| DE 🇩🇪 | 15 |
| FI 🇫🇮 | 6 |
| FR 🇫🇷 | 4 |
| SG 🇸🇬 | 4 |
| CH 🇨🇭 | 3 |
| SE 🇸🇪 | 2 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 305 | 170 | 49 | 27 |
| 2 | miladtahanian/sub.txt | 358 | 307 | 6 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 117 | 52 | 5 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 38 | 9 | 1 | 1 |
| 5 | MahanKenway/vless.txt | 153 | 72 | 3 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 91 | 26 | 12 | 6 |
| 10 | Au1rxx/v2ray-base64.txt | 1613 | 470 | 77 | 36 |
| 11 | 0xRadikal/configs.txt | 832 | 99 | 27 | 15 |
| 12 | configs_base64.txt | 5759 | 527 | 10 | 2 |
| 13 | F0rc3Run/proxies.txt | 93 | 3 | 1 | 1 |
| 14 | ermaozi/v2ray.txt | 234 | 130 | 0 | 0 |
| 15 | ninjastrikers/all.txt | 2271 | 393 | 12 | 6 |
| 16 | Farid-Karimi/mixed_iran.txt | 452 | 125 | 2 | 0 |
| 17 | liketolivefree/sub.txt | 110 | 34 | 2 | 1 |
| 18 | roosterkid/V2RAY_BASE64.txt | 38 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 342 | 74 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 232 | 32 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1467 | 582 | 3 | 1 |
| 22 | Mosifree/Reality | 209 | 43 | 0 | 0 |
| 23 | vless.txt | 765 | 218 | 14 | 5 |
| 24 | patterniha/configs.txt | 282 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8092 | 4050 | 68 | 29 |
| | **TOTAL** | **29618** | **9676** | **292** | **134** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
