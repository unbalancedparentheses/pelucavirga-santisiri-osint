# `pelucavirga-santisiri-osint`

A reproducible public-data OSINT and statistical analysis comparing X (Twitter) accounts **`@PelucaVirga`** (`id=1794389425549352960`) and **`@santisiri`** (`id=9321342`), built entirely from X API v2 snapshots collected on **2026-11-27**.

> **Scope & Epistemic Note:** This repository documents publicly observable social-graph, temporal, and topical patterns collected from X API v2 snapshots on **2026-11-27**. Public OSINT cannot substitute for platform-level identity records (IPs, device fingerprints, email/phone bindings); readers should inspect the raw JSON snapshots in `data/` and reproduce all calculations directly via `python3 scripts/analyze.py`.

---

## Executive Summary

| Signal | Observation | Assessment |
| :--- | :--- | :--- |
| **Account Creation & Dormancy** | `@PelucaVirga` created `2024-05-25` (~2 months after `@santisiri` joined the `@PlimPlimOficial` board in March 2024); **0 tweets** and **0 replies** to user ID `1794389425549352960` between May 2024 and Sep 20, 2026. | Unusual for a 31-follower account whose oldest followers are high-profile contacts. |
| **Earliest-Follower Social Graph** | **13 of 31 followers (41.9%)** have verified public X interactions or direct follows with `@santisiri`—including `@santisiri` directly following `@vlopezcom` (Pocoyó/Plim Plim MD, Spain), `@liendovictoria`, and `@emivelazquez6`, plus his brother **`@porliniers`** (Liniers, 641k followers, 46+/42+ posts), **`@poliamida`** (50+/49+), **`@elenriquecampos`** (16/45+), and 2021 `$UBI` beta tester **`@jorgeclaypole`** (51 followers, 9+/16+). | **Strongest signal**—consistent with X's phone-number/contact-book sync (*"Your contact joined X"*) at creation. |
| **Deleted Oct 28 Reply** | On Oct 28, 2026, `@santisiri` RT'd `@DiPace4` (`15:51:53 ART`) and replied (`15:52:04 ART`). **47.9 seconds later** (`15:52:51 ART`, decoded from Snowflake ID `2115517168108634439`), `@PelucaVirga` replied in that exact thread and later deleted it (`@PelucaVirga` follows neither `@DiPace4` nor `@santisiri`). | Strong temporal + contextual coincidence. |
| **Synchronized Topic Defenses** | Oct 17: Both defend Hernán Casciari (*"entregó TODAS las películas"* vs *"si existen las películas"*) **3 min 49 sec apart**. Oct 22: Both defend `@mgonto` / `@mbeaudroit` (Belo) against `@maxifirtman` **21 min apart**. Nov 14 & 26: `@PelucaVirga` calls `@fede_intern` *"Carrone el psicopata"* (unaccented, Siri's exact Nov 2025 epithet) and attacks Fede under his *"nada santi siri style"* tweet. | High thematic overlap across virtually all 21 tweets. |
| **Timestamp Proximity (Monte Carlo)** | On the **21 surviving tweets only** (unbiased): **0/21** within 1 min (account-switching floor), **7/21** within 4 min vs **3.20** expected (`p = 0.0295`), **9/21** within 8 min (`p = 0.0577`), **12/21** within 15 min (`p = 0.0539`), and threshold-free median gap **12.63 min** vs **25.41 min** (`p = 0.0627`). | Consistently elevated across all 4–15 min windows; zero simultaneous collisions. |
| **Posting Hours (ART, UTC-3)** | Identical dead sleep window (`01:00–05:59 ART`: **0.0%** vs **0.7%**) and nearly identical morning/midday/afternoon/evening shares (within ~2–3% per block). | Compatible with same operator *or* same Buenos Aires timezone. |

---

## 1. Account Profiles & Prior History

| Field | `@PelucaVirga` | `@santisiri` |
| :--- | :--- | :--- |
| **User ID** | `1794389425549352960` | `9321342` |
| **Created (UTC)** | `2024-05-25T15:26:07Z` | `2007-10-09T03:11:41Z` |
| **Display Name** | `Mierdahumana` | `santi` |
| **Location** | `Berazategui, Argentina` | `🇦🇷` |
| **Bio** | `Todos a la final.` | `divulgador. socio @PlimPlimOficial. alumni @ycombinator...` |
| **Tweets / Followers / Following** | `21` / `31` / `3` | `162,193` / `148,709` / `8,285` |
| **Surviving Tweet Range** | `2026-09-20` – `2026-11-26` | Continuous |

- `@PelucaVirga` follows only **3 accounts**: `@noticiasrevista`, `@tomasrebord`, and `@JMilei`.
- Full-archive searches for `from:1794389425549352960` and `to:1794389425549352960` across `2024-05-24` to `2026-09-20` return **0 results**, indicating no surviving public tweets—and no replies under any prior `@handle`—for more than two years after account creation.

---

## 2. Social Graph: The Earliest-Followers Cluster

X API v2 (`GET /2/users/:id/followers`) returns followers in reverse-chronological order (oldest at the bottom). Among `@PelucaVirga`'s **31 total followers**, **13 (41.9%)** have verified public X interactions or direct follows with `@santisiri` (including `@santisiri` directly following `@vlopezcom`, `@liendovictoria`, and `@emivelazquez6` in the first 7,000 of his followings), and **7 of the 8 oldest followers** (positions `#24`–`#31`) bridge **four otherwise unrelated circles** of `@santisiri`'s life:

| Order (`#31` = oldest) | Account | Description | Verified Connection to `@santisiri` |
| :---: | :--- | :--- | :--- |
| `#31` | **`@poliamida`** (38.8k) | Pola Oloixarac (Argentine novelist) | `50+` / `49+` bidirectional exchanges with `@santisiri` (e.g., [2057960338427908505](https://x.com/poliamida/status/2057960338427908505)). |
| `#30` | **`@GonzaloGarces5`** (13.7k) | Gonzalo Garcés (Argentine novelist) | Same literary circle as Oloixarac & Liendo (`16+` exchanges with `@poliamida`). |
| `#29` | **`@liendovictoria`** (21.0k) | Victoria Liendo (Argentine writer) | Close friend; `48+` / `49+` exchanges with `@santisiri`; **followed by `@santisiri`** (e.g., [2037647683226059063](https://x.com/liendovictoria/status/2037647683226059063)). |
| `#28` | **`@elenriquecampos`** (924) | Enrique Campos (political scientist / poet) | Personal friend (`16` / `45+` exchanges); `@santisiri` calls him *"my friend @elenriquecampos"* ([1121851400638607360](https://x.com/santisiri/status/1121851400638607360)); tweeted birthday wishes to Santi, Pia Mancini, and Roma Siri ([1260308595666825218](https://x.com/elenriquecampos/status/1260308595666825218)). |
| `#27` | **`@jorgeclaypole`** (**51**) | Small private account | Early **`$UBI` / Proof of Humanity beta tester** (`9+` / `16+` exchanges): *"$ubi 💧 being drip to @jorgeclaypole’s wallet..."* ([1370467445295751173](https://x.com/santisiri/status/1370467445295751173)). |
| `#26` | **`@vlopezcom`** (862) | Víctor M. López (MD of Zinkia / Pocoyó, Spain) | **Directly followed by `@santisiri`**; kids-animation collaborator in the Plim Plim orbit; appeared on `@UrbanaPlayFM` alongside Plim Plim creator Guillermo Pino and RT'd by `@santisiri` ([2088644094603968875](https://x.com/santisiri/status/2088644094603968875)). LinkedIn lists `@santisiri` on Plim Plim's board from March 2024—two months before `@PelucaVirga` was created (`2024-05-25`). |
| `#25` | **`@cuentahakeada`** (1.3k) | Argentine psychologist / writer | `1` / `26+` exchanges with `@santisiri` ([1812855362086694927](https://x.com/santisiri/status/1812855362086694927)). |
| `#24` | **`@HoracioGabastou`** (52) | Small private account | Direct mention from `@santisiri` (`1+`). |
| `#19` | **`@porliniers`** (641k) | Liniers / Ricardo Siri (Argentine cartoonist) | **Santiago Siri's brother**; `46+` / `42+` bidirectional exchanges with `@santisiri` (e.g., [2110927635484233847](https://x.com/porliniers/status/2110927635484233847)). |
| `#13`, `#7`, `#5` | **`@ignaluna98`**, **`@emivelazquez6`**, **`@ferfperalta`** | Argentine crypto / political accounts | `@emivelazquez6` (`46+`/`49+`, **followed by `@santisiri`**), `@ferfperalta` (`17`/`47+`), `@ignaluna98` (`7` mentions). |

**Mechanism:** A dormant account with 0 public tweets between May 2024 and Sep 2026 cannot organically attract a 51-follower `$UBI` beta tester, a Spain-based Pocoyó executive, a personal family friend, and Liniers as its earliest followers. That exact intersection is characteristic of X's **contact-book sync recommendation** (*"Your contact joined X"*) triggered when an account is registered with a phone number or email address already saved in those individuals' address books.

---

## 3. Temporal & Topical Synchronization

### A. Oct 28, 2026 — Deleted Reply 47.9 Seconds After `@santisiri`
1. `15:13:10 ART`: `@DiPace4` posts `#Conferencia Del otro lado del charco con @santisiri Bo!!🇺🇾` ([2115507179654455543](https://x.com/DiPace4/status/2115507179654455543)).
2. `15:51:53 ART`: `@santisiri` retweets `@DiPace4` ([2115516921471021230](https://x.com/santisiri/status/2115516921471021230)).
3. `15:52:04.045 ART`: `@santisiri` replies *"un lujo la charla toda esta mañana!"* ([2115516967214084526](https://x.com/santisiri/status/2115516967214084526)).
4. `15:52:51.942 ART` (**+47.9 seconds**, decoded from Snowflake ID `2115517168108634439`): `@PelucaVirga` replies in the same thread and subsequently **deletes the tweet**. Evidence survives in `@notengo19866`'s reply ([2115531999436050790](https://x.com/notengo19866/status/2115531999436050790)): `@PelucaVirga @DiPace4 @santisiri JAJAJAJAJAJAJAJA TREMENDO MOGOLICO`. `@PelucaVirga` does not follow `@DiPace4` or `@santisiri`, and `@santisiri` did not post again for 3 hours.

### B. Oct 17, 2026 — Synchronized Hernán Casciari Defense (3 min 49 sec apart)
- `10:31:20 ART` — `@PelucaVirga` ([2111449987133649365](https://x.com/PelucaVirga/status/2111449987133649365)): *"Sobre el tema Casciari... Casciari entregó TODAS las películas. Quizás no fue lo más inteligente de su parte decir en la radio que todos iban a ganar algo, pero si dio la cara."*
- `10:35:09 ART` (**+3.82 min**) — `@santisiri` ([2111450945838264811](https://x.com/santisiri/status/2111450945838264811)): *"si existen las películas hablar de estafa me parece muy tirado de los pelos y un tanto mala leche. un negocio puede salir bien o salir mal, pero una vez más tuiter elige el linchamiento gratuito."*

### C. Oct 22–23, 2026 — Synchronized Belo / `@mgonto` / `@mbeaudroit` Defense vs `@maxifirtman`
- `Oct 22 22:57 & 23:06 ART`: `@PelucaVirga` attacks `@maxifirtman` and `@eudtoxic` defending Belo/Gonto/Beaudroit ([2113449773307187527](https://x.com/PelucaVirga/status/2113449773307187527), [2113452071013773732](https://x.com/PelucaVirga/status/2113452071013773732)).
- `Oct 22 23:28 & 23:40 ART` (**+21 min**): `@santisiri` enters the exact same `@mgonto` / `@mbeaudroit` Belo-layoff debate across 5 replies ([2113457463609409806](https://x.com/santisiri/status/2113457463609409806), [2113460614660276326](https://x.com/santisiri/status/2113460614660276326)). In our 1-month window alone, `@santisiri` mentioned `@mgonto` **19×** and `@mbeaudroit` **9×**.

### D. Closest Interleaving Pairs (within 5 minutes, all times ART)

| Date | Gap | `@PelucaVirga` (ART) | `@santisiri` (ART) | Context |
| :--- | ---: | :--- | :--- | :--- |
| 28 Oct | **+47.9 s** | `15:52:51` *(deleted)* | `15:52:04` | **Same thread** (`@DiPace4` photo with `@santisiri`) |
| 11 Nov | **−1.32 min** | `13:04:53` | `13:03:34` | PV replies to `@NegroCensurado`; SS posts *"de pie señores."* |
| 22 Nov | **+1.73 min** | `19:20:05` | `19:21:49` | PV attacks `@slcaputo`; SS replies to `@AlejoYacanto` |
| 17 Nov | **+1.98 min** | `17:46:42` | `17:48:41` | PV defends Pergolini; SS replies to `@MathiasChu` |
| 23 Nov | **+2.12 min** | `10:51:18` | `10:53:25` | PV viral TendenciasX reply; SS asks about Grok Bot vs WhatsApp |
| 23 Nov | **−2.73 min** | `10:51:18` | `10:48:34` | SS lyric quote; PV viral TendenciasX reply |
| 23 Oct | **−3.33 min** | `13:55:05` | `13:51:45` | SS replies about `@elprimerfeca`; PV replies in Firtman/Gonto thread |
| 17 Oct | **+3.82 min** | `10:31:20` | `10:35:09` | **Same topic**: both defend Hernán Casciari |
| 14 Nov | **+4.00 min** | `11:08:25` | `11:12:25` | PV calls Carrone *"el psicopata"* in UBA thread; SS posts game satire |

Across all 22 timestamps, there are **0 simultaneous collisions (<30 seconds)**.

### E. Monte Carlo Permutation Test (`N = 10,000`, seed `42`)

![Monte Carlo null distribution of posts within 4 minutes](charts/monte_carlo_gaps.svg)

Sampling random timestamps on the exact same ART calendar dates from `@santisiri`'s empirical hour-of-day distribution (computed across all 871 `@santisiri` tweets in `data/`):

| Dataset | Metric / Window | Expected by Chance | Observed | p-value |
| :--- | :---: | :---: | :---: | :---: |
| **21 surviving tweets only** *(unbiased primary)* | **Median nearest gap** *(threshold-free)* | `25.41 min` | **`12.63 min`** | `0.0627` |
| **21 surviving tweets only** *(unbiased primary)* | `≤ 1 min` *(simultaneous floor)* | `0.98` | `0` | `1.0000` |
| **21 surviving tweets only** | `≤ 2 min` | `1.83` | `3` | `0.2728` |
| **21 surviving tweets only** | `≤ 4 min` | `3.20` | **`7`** | **`0.0295`** |
| **21 surviving tweets only** | `≤ 5 min` | `3.82` | `7` | `0.0682` |
| **21 surviving tweets only** | `≤ 8 min` | `5.39` | **`9`** | `0.0577` |
| **21 surviving tweets only** | `≤ 15 min` | `8.02` | **`12`** | `0.0539` |
| *Sensitivity check: all 22 (incl. Oct 28 deleted)* | `≤ 4 min` | `3.25` | `8` | `0.0080`* |

*\*Selection-bias note:* The Oct 28 deleted reply (`2115517168108634439`) was discovered by searching replies inside `@santisiri`'s thread, so including it in the permutation count biases the p-value downward. The **21 surviving tweets** rows (especially the threshold-free median test, `p = 0.0607`, and `≤ 4 min`, `p = 0.0295`) are the unbiased figures.

---

## 4. Posting-Hour Distribution (ART = UTC-3, excluding pure RTs)

![Posting hours distribution in ART](charts/posting_hours.svg)

| Time Block (ART) | `@PelucaVirga` (`n=21`) | `@santisiri` (`n=677`) |
| :--- | :---: | :---: |
| `00:00–00:59` | 1 (4.8%) | 18 (2.7%) |
| **`01:00–05:59` (Sleep)** | **0 (0.0%)** | **5 (0.7%)** *(0 between 03:00–05:59)* |
| `06:00–09:59` (Morning) | 3 (14.3%) | 101 (14.9%) |
| `10:00–14:59` (Midday peak) | 8 (38.1%) | 275 (40.6%) |
| `15:00–19:59` (Afternoon) | 5 (23.8%) | 145 (21.4%) |
| `20:00–23:59` (Evening) | 4 (19.0%) | 133 (19.6%) |

---

## 5. Shared Targets, Allies & Lexical Markers

Across `@PelucaVirga`'s 21 tweets:
- **Anti-`@fede_intern` / Carrone** (4 tweets: Nov 14 & Nov 26): Uses unaccented `"psicopata"` (`"¿Carrone el psicopata que explota gente por dos mangos? Que hace @danielhadad en esa foto!?"`, [2121606178937717029](https://x.com/PelucaVirga/status/2121606178937717029))—the exact unaccented word `@santisiri` used in Nov 2025 ([1994390892489437485](https://x.com/santisiri/status/1994390892489437485), [1994850020336750961](https://x.com/santisiri/status/1994850020336750961))—and attacks `@fede_intern` 3× on Nov 26 directly under Fede's *"nada santi siri style"* tweet ([2126034034518290747](https://x.com/PelucaVirga/status/2126034034518290747); full untruncated `note_tweet` text of `2126008925120000120` archived in [`archive/beef_2025_2026_full_note_tweets.json`](archive/beef_2025_2026_full_note_tweets.json)). See [`docs/beef_timeline.md`](docs/beef_timeline.md) for the complete 2023–2026 history between `@santisiri` and `@fede_intern`.
- **Pro-Casciari / Orsai** (2 tweets: Oct 12, Oct 17) & **Pro-Mario Pergolini** against *"boomer"* criticism (Nov 17, [2122793574194409784](https://x.com/PelucaVirga/status/2122793574194409784); cf. Siri's *"mario pergolini aún más es boomer y la tiene clarísima"*, [1993142491827388823](https://x.com/santisiri/status/1993142491827388823)).
- **Pro-`@mgonto` / `@mbeaudroit`, Anti-`@maxifirtman` / `@eudtoxic`** (6 tweets: Oct 22–23).
- **Anti-`@MauroStendel` / Ozempic** (Sep 20, [2101509370802581505](https://x.com/PelucaVirga/status/2101509370802581505); cf. Siri's Dec 2025 feud with Stendel and Oct 12, 2026 *"la verdadera hombría hoy es no tomar ozempic"*).
- **Anti-`@slcaputo`** (Nov 22) & **Anti-`@Tomidiazcueto` on `$LIBRA`** (Oct 29).
- **Identity & lexical clues**:
  - *"Publicar libros NO ES difícil!"* ([2113686883951616358](https://x.com/PelucaVirga/status/2113686883951616358))
  - *"FLACO Mira si no voy a conocer O’reilly con sus bichos de mierda en las tapas. Mastering Bitcoin el único libro decente."* ([2113786305272492500](https://x.com/PelucaVirga/status/2113786305272492500))
  - *"Sos la definición misma de ATTENTION WHORE."* ([2113609959904800796](https://x.com/PelucaVirga/status/2113609959904800796)) — same English phrase `@santisiri` used in Oct 2025 (`1984062086276645184`; appears past the 280-char cutoff in `note_tweet.text`, archived in [`archive/beef_2025_2026_full_note_tweets.json`](archive/beef_2025_2026_full_note_tweets.json)).
  - Double-dot `..` punctuation (`"llamar nabo a absolutamente nadie.. no solamente"`, [2113449773307187527](https://x.com/PelucaVirga/status/2113449773307187527)), a recurring habit in `@santisiri`'s tweets.

---

## 6. External Timestamped Snapshot (Wayback Machine)

Direct Wayback Machine captures of `x.com` returned `HTTP 523` (X blocks automated archivers; logged in `archive/wayback_submissions.json`). To establish an independent third-party timestamp for the entire preserved archive, `archive/SHA256SUMS.txt` (containing SHA-256 hashes of every archived JSON, markdown, and media file at tag `snapshot-2026-11-27`) was snapshotted on the Wayback Machine:

- **Wayback Machine (`SHA256SUMS.txt` at `2026-11-27 19:46:25 UTC`):**  
  https://web.archive.org/web/20261127194625/https://raw.githubusercontent.com/unbalancedparentheses/pelucavirga-santisiri-osint/snapshot-2026-11-27/archive/SHA256SUMS.txt

---

## 7. Reproducibility

All numbers, tables, Snowflake timestamp decodings, and Monte Carlo p-values can be reproduced directly from the committed JSON snapshots without an API key:

```bash
python3 scripts/analyze.py
python3 scripts/generate_charts.py
```

To re-fetch fresh data from the X API v2 (requires your own Bearer Token):

```bash
export X_BEARER_TOKEN="..."
python3 scripts/fetch.py
```

### Repository Structure
- `README.md` — Main forensic report and summary tables
- `archive/` — Tamper-evident preservation snapshot in case `@PelucaVirga` deletes tweets or the profile:
  - [`archive/pelucavirga_all_tweets.md`](archive/pelucavirga_all_tweets.md) — Complete verbatim archive of all 21 `@PelucaVirga` tweets, full metadata, parent/quoted tweet context, and Oct 28 deleted-tweet evidence
  - `archive/pelucavirga_profile_snapshot.json` & `archive/pelucavirga_tweets_with_media.json` — Raw X API v2 profile & media-expanded tweet snapshots
  - `archive/beef_2025_2026_full_note_tweets.json` — Raw X API v2 `note_tweet` records for all 27 key long-form 2025–2026 beef tweets (preserving full untruncated text)
  - `archive/media/` — Saved copy of `@PelucaVirga`'s avatar and attached tweet media
  - `archive/SHA256SUMS.txt` — SHA-256 integrity manifest for all `archive/` and `data/` files
- `charts/` — Reproducible SVG visualizations generated from `data/`
- `docs/beef_timeline.md` — Full chronological log of the `@santisiri` vs `@fede_intern` history (2023–2026)
- `scripts/analyze.py` — Zero-dependency reproduction script (Snowflake decoder, hourly distribution, closest pairs, Monte Carlo test, follow graph)
- `scripts/generate_charts.py` — Zero-dependency SVG chart generator
- `scripts/fetch.py` — X API v2 collection script (reads `X_BEARER_TOKEN` from environment)
- `data/` — Raw public X API v2 JSON snapshots collected `2026-11-27`
