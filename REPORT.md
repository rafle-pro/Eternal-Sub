# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46286353508
- **Date (UTC):** 2026-11-29 16:56
- **Duration:** 4 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9357 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9002 configs — **alive:** 263 (188 in allowed countries, 75 in other countries skipped)
- **Gemini-OK:** 122 of 188 (66 Gemini-blocked)
- **Quality rejects:** 67 (jitter=27, ka=23, dl=14, up=3) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **84** configs = **84** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 35 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 21 |
| US 🇺🇸 | 19 |
| DE 🇩🇪 | 18 |
| SG 🇸🇬 | 15 |
| FI 🇫🇮 | 7 |
| GB 🇬🇧 | 1 |
| FR 🇫🇷 | 1 |
| TR 🇹🇷 | 1 |
| CH 🇨🇭 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 147 | 65 | 36 | 22 |
| 2 | miladtahanian/sub.txt | 282 | 237 | 6 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 62 | 6 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 25 | 14 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 144 | 63 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 70 | 27 | 6 | 5 |
| 10 | Au1rxx/v2ray-base64.txt | 1446 | 425 | 22 | 13 |
| 11 | 0xRadikal/configs.txt | 583 | 120 | 34 | 12 |
| 12 | configs_base64.txt | 5721 | 525 | 14 | 4 |
| 13 | F0rc3Run/proxies.txt | 85 | 2 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 236 | 125 | 2 | 0 |
| 15 | ninjastrikers/all.txt | 2298 | 360 | 13 | 2 |
| 16 | Farid-Karimi/mixed_iran.txt | 454 | 132 | 4 | 1 |
| 17 | liketolivefree/sub.txt | 156 | 84 | 1 | 1 |
| 18 | roosterkid/V2RAY_BASE64.txt | 25 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 348 | 74 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 274 | 33 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1467 | 556 | 8 | 5 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| 23 | vless.txt | 765 | 255 | 24 | 13 |
| 24 | patterniha/configs.txt | 210 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8099 | 4159 | 85 | 39 |
| | **TOTAL** | **28952** | **9619** | **263** | **122** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
