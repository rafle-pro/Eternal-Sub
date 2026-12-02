# Github-Gemini — Build Report

- **Run:** https://github.com/rafle-pro/Eternal-Sub/actions/runs/46861119127
- **Date (UTC):** 2026-12-02 10:31
- **Duration:** 5 min
- **Xray core:** v26.11.9

## Funnel

- **No-fingerprint excluded:** 9209 configs (require_fingerprint=true — no uTLS fp in link)
- **Tested:** 9427 configs — **alive:** 530 (413 in allowed countries, 117 in other countries skipped)
- **Gemini-OK:** 139 of 413 (274 Gemini-blocked)
- **Quality rejects:** 103 (jitter=46, dl=32, up=13, ka=12) — ka=keep-alive, jitter, dl=download/speed, up=upload
- **GreyNoise excluded:** 2 configs (super-noisy / suspicious / malicious scanner IPs filtered out)
- **In sub:** **99** configs = **99** ♊Gemini + **0** alive-only (allowed country, no Gemini, passed quality)
- **Excluded alive-only:** 209 configs passed quality but are NOT in the sub (include_alive_no_gemini=false)

## ♊Gemini configs in sub by country

| Country | Gemini-OK |
|---|---|
| NL 🇳🇱 | 30 |
| US 🇺🇸 | 22 |
| DE 🇩🇪 | 17 |
| SG 🇸🇬 | 11 |
| FI 🇫🇮 | 8 |
| FR 🇫🇷 | 5 |
| GB 🇬🇧 | 2 |
| CH 🇨🇭 | 2 |
| TR 🇹🇷 | 1 |
| AU 🇦🇺 | 1 |

## Per-subscription performance

| # | Subscription | Fetched | Unique | Alive | Gemini OK |
|---|---|---|---|---|---|
| 1 | pourih/verified.txt | 173 | 91 | 44 | 21 |
| 2 | miladtahanian/sub.txt | 190 | 142 | 15 | 7 |
| 3 | R3ZARAHIMI/Original-Configs.txt | 138 | 65 | 9 | 3 |
| 4 | roosterkid/V2RAY_RAW.txt | 29 | 10 | 0 | 0 |
| 5 | MahanKenway/vless.txt | 150 | 73 | 3 | 0 |
| 6 | luckylukam/configs_tested.txt | 125 | 75 | 0 | 0 |
| 7 | ThomasJasperthecat/sublist1.txt | 0 | 0 | 0 | 0 |
| 8 | teknovpnhub/test2 | 5640 | 2185 | 0 | 0 |
| 9 | iampedii/base64.txt | 108 | 45 | 11 | 1 |
| 10 | Au1rxx/v2ray-base64.txt | 1528 | 425 | 93 | 18 |
| 11 | 0xRadikal/configs.txt | 997 | 179 | 75 | 27 |
| 12 | configs_base64.txt | 6009 | 627 | 22 | 4 |
| 13 | F0rc3Run/proxies.txt | 87 | 4 | 1 | 1 |
| 14 | ermaozi/v2ray.txt | 249 | 132 | 1 | 0 |
| 15 | ninjastrikers/all.txt | 2341 | 430 | 23 | 6 |
| 16 | Farid-Karimi/mixed_iran.txt | 491 | 128 | 1 | 0 |
| 17 | liketolivefree/sub.txt | 272 | 153 | 6 | 3 |
| 18 | roosterkid/V2RAY_BASE64.txt | 29 | 0 | 0 | 0 |
| 19 | MhdiTaheri/mix.txt | 358 | 70 | 0 | 0 |
| 20 | barry-far/Sub4.txt | 432 | 139 | 1 | 1 |
| 21 | 10ium/merged_base64 | 1326 | 454 | 67 | 1 |
| 22 | Mosifree/Reality | 209 | 40 | 0 | 0 |
| 23 | vless.txt | 909 | 289 | 10 | 5 |
| 24 | patterniha/configs.txt | 102 | 0 | 0 | 0 |
| 25 | mheidari98/vless | 8742 | 4507 | 148 | 41 |
| 26 | mehrtat/vless.txt | 68 | 0 | 0 | 0 |
| | **TOTAL** | **30702** | **10263** | **530** | **139** |

**Subscription:** https://raw.githubusercontent.com/rafle-pro/Eternal-Sub/main/Github-Gemini.txt
