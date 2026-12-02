# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46796630312
- **Date (UTC):** 2026-12-02 02:44
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9208 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9687 configs — **alive:** 632 (499 in allowed countries, 133 in other countries skipped)
- **Gemini-OK:** 190 of 499 (309 Gemini-blocked)
- **Quality rejects:** 138 (jitter=84, dl=29, ka=17, up=8) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **In sub:** **172** configs = **172** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 189 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 56 |
| US 🇺🇸 | 41 |
| DE 🇩🇪 | 28 |
| FR 🇫🇷 | 13 |
| FI 🇫🇮 | 11 |
| SG 🇸🇬 | 10 |
| CH 🇨🇭 | 5 |
| GB 🇬🇧 | 4 |
| SE 🇸🇪 | 2 |
| TR 🇹🇷 | 1 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 91 | 47 | 22 |
| 2 | miladtahanian/sub.txt | 190 | 142 | 17 | 8 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 140 | 69 | 11 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 35 | 11 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 146 | 66 | 3 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 134 | 63 | 11 | 3 |
| 10 | Au1rxx/v2ray-base64.txt | 1453 | 421 | 91 | 33 |
| 11 | 0xRadikal/configs.txt | 1263 | 281 | 97 | 33 |
| 12 | configs_base64.txt | 5976 | 592 | 24 | 9 |
| 13 | F0rc3Run/proxies.txt | 80 | 4 | 2 | 2 |
| 14 | ermaozi/v2ray.txt | 249 | 127 | 1 | 1 |
| 15 | ninjastrikers/all.txt | 2341 | 375 | 17 | 2 |
| 16 | Farid-Karimi/mixed_iran.txt | 567 | 166 | 1 | 0 |
| 17 | liketolivefree/sub.txt | 272 | 152 | 11 | 9 |
| 18 | roosterkid/V2RAY_BASE64.txt | 35 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 358 | 70 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 349 | 105 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1449 | 537 | 84 | 5 |
| 22 | Mosifree/Reality | 209 | 40 | 0 | 0 |
| 23 | vless.txt | 1029 | 592 | 8 | 1 |
| 24 | patterniha/configs.txt | 102 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8742 | 4381 | 207 | 58 |
| | **TOTAL** | **31057** | **10545** | **632** | **190** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
