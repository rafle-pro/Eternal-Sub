# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46377926614
- **Date (UTC):** 2026-11-30 08:04
- **Duration:** 4 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9374 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 8934 configs — **alive:** 321 (242 in allowed countries, 79 in other countries skipped)
- **Gemini-OK:** 160 of 242 (82 Gemini-blocked)
- **Quality rejects:** 83 (jitter=40, ka=18, dl=15, up=10) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **109** configs = **109** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 48 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 37 |
| US 🇺🇸 | 26 |
| DE 🇩🇪 | 16 |
| FI 🇫🇮 | 10 |
| SG 🇸🇬 | 7 |
| CH 🇨🇭 | 4 |
| FR 🇫🇷 | 2 |
| TR 🇹🇷 | 2 |
| SE 🇸🇪 | 2 |
| GB 🇬🇧 | 1 |
| AU 🇦🇺 | 1 |
| CA 🇨🇦 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 289 | 147 | 54 | 35 |
| 2 | miladtahanian/sub.txt | 348 | 308 | 5 | 4 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 58 | 9 | 2 |
| 4 | roosterkid/V2RAY_RAW.txt | 40 | 16 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 153 | 63 | 2 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 130 | 29 | 7 | 3 |
| 10 | Au1rxx/v2ray-base64.txt | 1446 | 421 | 23 | 10 |
| 11 | 0xRadikal/configs.txt | 719 | 162 | 63 | 24 |
| 12 | configs_base64.txt | 5793 | 511 | 9 | 1 |
| 13 | F0rc3Run/proxies.txt | 91 | 3 | 0 | 0 |
| 14 | ermaozi/v2ray.txt | 224 | 115 | 5 | 0 |
| 15 | ninjastrikers/all.txt | 2271 | 337 | 9 | 5 |
| 16 | Farid-Karimi/mixed_iran.txt | 452 | 127 | 2 | 1 |
| 17 | liketolivefree/sub.txt | 110 | 45 | 11 | 8 |
| 18 | roosterkid/V2RAY_BASE64.txt | 40 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 348 | 75 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 234 | 33 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1467 | 584 | 5 | 3 |
| 22 | Mosifree/Reality | 209 | 43 | 0 | 0 |
| 23 | vless.txt | 855 | 275 | 12 | 4 |
| 24 | patterniha/configs.txt | 282 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 7956 | 3928 | 105 | 60 |
| | **TOTAL** | **29360** | **9540** | **321** | **160** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
