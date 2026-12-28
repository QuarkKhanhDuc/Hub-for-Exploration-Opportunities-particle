# Wave 7D — Cached APAC `astro` Recovery Notes

Date: 2026-12-29
Scope: **Zero network calls.** Recovered missed live `HTTP 200` APAC `astro` pages already cached in `scratch/raw_wave7b/` and `scratch/raw_wave7c/` across **5** touched `astro` country folders (`CHN`, `IND`, `JPN`, `KOR`, `TWN`).

## 1. Before / After Global Metrics

| Metric | Post-Wave 7C | Post-Wave 7D | Delta |
|---|---:|---:|---:|
| Total researcher records | 59,033 | **59,580** | **+547** |
| Unique personal links | 19,299 | **19,517** | **+218** |
| Field/country JSON files | 181 | **181** | **+0** |
| SVG country shapes | 179 | **179** | **+0** |
| `astro/apac` active institutions | 58 | **81** | **+23** |
| `astro/apac` unique people | 3,225 | **3,765** | **+540** *(~7 overlap)* |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** (`149` rs/eu, `38` sat/eu unchanged) |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | 11 | **11** | **+0** |

Role breakdown (post-Wave 7D):
`staff=21,901`, `emeritus=1,213`, `researcher=11,580`, `postdoc=6,048`, `student=11,634`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+0`); `4,253` Vietnamese strings without English.

## 2. Recovery Pipeline (`scratch/process_wave7d_apac_recovery.py`)

Added high-precision DOM strategies on top of Wave 7C without re-fetching any URL:
- **Mailto-anchored cards** (`a[href^="mailto:"]` walking up to nearest card container with 1 mailto).
- **Repeating staff cards** (`.card`, `.views-row`, `article`, `.profile`, `.member`, etc.).
- **Heading-grouped English name lists** (e.g., `WHU Astro`: `Professors` / `Researchers` sections).
- **Targeted verified DOM selectors:** `div.mystyle01 a[href][title]` (**XMU Astro**), `.views-field-field-full-name` (**IIT Bombay** Drupal).
- **Bilingual CJK cleanup & strict filtering:** strips CJK characters only when a valid Latin name is present (never invents pinyin), strips honorifics (`Prof.`, `Dr.`, `Assoc. Prof.`), rejects non-person tokens (`Inspire Hep`, `Scientific Interest`, etc.), and guards `ASTRO_KOR_KHU_ASTRO`, `ASTRO_JPN_KGU_ASTRO`, `ASTRO_AUS_UOW_PHYS`.
- Preflight: `TOTAL HARD PREFLIGHT ERRORS: 0`; missing `@city`: `0`; build/audit: `0 errors`; `verify_atlas.cjs --check astro/CHN,astro/IND,astro/JPN,astro/KOR,astro/TWN` → **`verify_atlas PASSED.`**

## 3. Country-Level `verify_atlas` Results (5 Touched `astro` Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `astro/CHN` | 12 | 629 | 100.0% | 0.0% |
| `astro/IND` | 21 | 1,028 | 100.0% | 0.0% |
| `astro/JPN` | 20 | 749 | 100.0% | 0.0% |
| `astro/KOR` | 9 | 100 | 100.0% | 0.0% |
| `astro/TWN` | 5 | 173 | 100.0% | 0.0% |

## 4. All 23 Newly Recovered `astro/apac` Institutions (`+547` raw people)

- **IND (10):** IIT Bombay — Dept. of Physics (`102`), IISER Mohali — Dept. of Physical Sciences (`52`), University of Delhi — Dept. of Physics & Astrophysics (`48`), IIT Delhi — Dept. of Physics (`46`), IIT Roorkee — Dept. of Physics (`31`), Physical Research Laboratory (PRL) — Astronomy & Astrophysics (`28`), IIT Guwahati — Dept. of Physics (`23`), IIT Madras — Dept. of Physics (`14`), IISER Kolkata — CESSI (`11`), IIST — Dept. of Earth & Space Sciences (`7`)
- **CHN (5):** Fudan University — Dept. of Physics / Astrophysics (`28`), Xiamen University — Dept. of Astronomy (`19`), Wuhan University — Dept. of Astronomy (`18`), UCAS — School of Astronomy & Space Science (`7`, international faculty), Sun Yat-sen University (SYSU) — School of Physics & Astronomy (`6`)
- **KOR (4):** KASI — Korea Astronomy and Space Science Institute (`11`), POSTECH — Dept. of Physics (`7`), Hanyang University — Dept. of Physics (`7`), Ewha Womans University — Dept. of Physics (`3`)
- **JPN (2):** Osaka University — Theoretical Astrophysics / Space Earth (`31`), Chiba University — Theoretical Astrophysics / Particle & Astrophysics (`5`)
- **TWN (2):** National Taiwan Normal University (NTNU) — Center of Astronomy & Gravitation (`29`), National Sun Yat-sen University (NSYSU) — Dept. of Physics (`14`)

Count check: `10 (IND) + 5 (CHN) + 4 (KOR) + 2 (JPN) + 2 (TWN) = 23` new institutions.

## 5. Explicit Scope Caveat

- **Clean pure-astronomy / astrophysics / space-science units (`12`):** `Osaka Astro` (`31`), `NTNU CAG` (`29`), `PRL AA` (`28`), `Fudan Astro` (`28`), `XMU Dept. of Astronomy` (`19`), `WHU Dept. of Astronomy` (`18`), `KASI` (`11`), `IISER Kolkata CESSI` (`11`), `UCAS SAA` (`7`), `IIST ESS` (`7`), `SYSU SPA` (`6`), `Chiba Astro` (`5`).
- **Broader-than-astro Physics / Physical Sciences departments (`11`):** `IIT Bombay` (`102`), `IISER Mohali` (`52`), `Delhi Physics & Astrophysics` (`48`), `IIT Delhi` (`46`), `IIT Roorkee` (`31`), `IIT Guwahati` (`23`), `IIT Madras` (`14`), `NSYSU Physics` (`14`), `POSTECH Physics` (`7`), `Hanyang Physics` (`7`), `Ewha Physics` (`3`).
- **Remaining unrecovered cached pages (`32` `too_few`):** Mostly JS-rendered SPAs (`KIAS`, `UNIST`, `SUSTech`, `NTHU IoA`, `RIKEN`) or pure-CJK pages (`SHAO`, `BNU`, `SHNU`, `GZHU`, `Ehime`, `Hiroshima HASC`). We never fabricate pinyin or bypass anti-bot/JS walls.

## 6. `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md` (deduplicated `astro/world` is `25,896`; sum of EU+NA+APAC regional uniques is `25,973`):

| Region | Unique People | Active Inst. | Benchmark | Coverage | Gap to 80% |
|---|---:|---:|---:|---:|---:|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **0** *(target met)* |
| `astro/na` | 9,151 | 401 | 11,500 | **79.6%** | **49** *(target: 9,200)* |
| `astro/apac` | 3,765 | 81 | 7,500 | **50.2%** *(+7.2 pp)* | **2,235** *(target: 6,000)* |
| **Combined `EU+NA+APAC`** | **25,973** | **879** | **34,000** | **76.4%** *(+1.6 pp)* | **1,227** *(target: 27,200)* |

`astro/apac` has now crossed **50.2%** of its R&D benchmark (`3,765 / 7,500`), and combined `EU+NA+APAC` stands at **76.4%** — only **1,227** researchers away from **80% (`27,200`)**!
