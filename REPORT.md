# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46276670753
- **Date (UTC):** 2026-11-29 15:11
- **Duration:** 3 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 7790 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 5099 configs — **alive:** 180 (128 in allowed countries, 52 in other countries skipped)
- **Gemini-OK:** 80 of 128 (48 Gemini-blocked)
- **Quality rejects:** 51 (jitter=17, ka=15, dl=14, up=5) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **48** configs = **48** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 27 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 12 |
| SG 🇸🇬 | 12 |
| US 🇺🇸 | 10 |
| DE 🇩🇪 | 9 |
| FI 🇫🇮 | 4 |
| GB 🇬🇧 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 147 | 65 | 30 | 20 |
| 2 | miladtahanian/sub.txt | 282 | 237 | 12 | 3 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 143 | 62 | 9 | 5 |
| 4 | roosterkid/V2RAY_RAW.txt | 32 | 15 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 148 | 73 | 1 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 40 | 13 | 5 | 1 |
| 10 | Au1rxx/v2ray-base64.txt | 1446 | 426 | 22 | 17 |
| 11 | 0xRadikal/configs.txt | 571 | 128 | 45 | 16 |
| 12 | configs_base64.txt | 5692 | 516 | 15 | 3 |
| 13 | F0rc3Run/proxies.txt | 85 | 2 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 236 | 125 | 1 | 0 |
| 15 | ninjastrikers/all.txt | 2298 | 355 | 13 | 1 |
| 16 | Farid-Karimi/mixed_iran.txt | 454 | 130 | 2 | 1 |
| 17 | liketolivefree/sub.txt | 156 | 84 | 1 | 0 |
| 18 | roosterkid/V2RAY_BASE64.txt | 32 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 348 | 74 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 274 | 33 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1495 | 584 | 5 | 3 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| 23 | vless.txt | 765 | 264 | 19 | 10 |
| | **TOTAL** | **20618** | **5487** | **180** | **80** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
