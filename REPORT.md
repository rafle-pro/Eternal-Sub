# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46667967031
- **Date (UTC):** 2026-12-01 14:35
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9179 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9190 configs — **alive:** 530 (421 in allowed countries, 109 in other countries skipped)
- **Gemini-OK:** 188 of 421 (233 Gemini-blocked)
- **Quality rejects:** 179 (jitter=83, dl=60, ka=22, up=14) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **125** configs = **125** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 115 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 42 |
| US 🇺🇸 | 26 |
| DE 🇩🇪 | 19 |
| FI 🇫🇮 | 12 |
| SG 🇸🇬 | 11 |
| FR 🇫🇷 | 6 |
| GB 🇬🇧 | 2 |
| AE 🇦🇪 | 2 |
| TR 🇹🇷 | 2 |
| SE 🇸🇪 | 1 |
| CH 🇨🇭 | 1 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 91 | 48 | 25 |
| 2 | miladtahanian/sub.txt | 155 | 126 | 4 | 2 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 140 | 67 | 11 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 31 | 14 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 146 | 66 | 3 | 1 |
| 6 | luckylukam/configs_tested.txt | 125 | 76 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 87 | 44 | 9 | 3 |
| 10 | Au1rxx/v2ray-base64.txt | 1534 | 503 | 80 | 34 |
| 11 | 0xRadikal/configs.txt | 964 | 159 | 58 | 31 |
| 12 | configs_base64.txt | 5836 | 490 | 16 | 4 |
| 13 | F0rc3Run/proxies.txt | 80 | 4 | 2 | 2 |
| 14 | ermaozi/v2ray.txt | 240 | 123 | 19 | 12 |
| 15 | ninjastrikers/all.txt | 2297 | 430 | 21 | 6 |
| 16 | Farid-Karimi/mixed_iran.txt | 567 | 188 | 7 | 1 |
| 17 | liketolivefree/sub.txt | 110 | 35 | 3 | 2 |
| 18 | roosterkid/V2RAY_BASE64.txt | 31 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 360 | 71 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 349 | 96 | 0 | 0 |
| 21 | 10ium/merged_base64 | 1449 | 523 | 89 | 5 |
| 22 | Mosifree/Reality | 209 | 41 | 0 | 0 |
| 23 | vless.txt | 1029 | 594 | 11 | 5 |
| 24 | patterniha/configs.txt | 102 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8212 | 4010 | 149 | 52 |
| | **TOTAL** | **29866** | **9936** | **530** | **188** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
