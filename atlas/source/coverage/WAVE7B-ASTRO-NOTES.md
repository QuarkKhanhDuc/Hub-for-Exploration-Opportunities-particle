# Wave 7B — Astronomy & Astrophysics (`astro`) Ingestion Notes

Date: 2026-12-28
Scope: 5 user-provided Gemini Web JSON batches (`141` unique targets, `268` unique URL probes) across 11 `astro` country folders (`AUS`, `CAN`, `CHN`, `IDN`, `IND`, `JPN`, `KOR`, `MEX`, `NZL`, `TWN`, `USA`).

## 1. Input Batches

- `c:\Users\HP\Downloads\gemini-code-1798474430505.json` (`30` APAC targets: `JPN`/`CHN`/`KOR`)
- `c:\Users\HP\Downloads\gemini-code-1798474495022.json` (`27` APAC targets: `IND`/`AUS`/`TWN`/`NZL`)
- `c:\Users\HP\Downloads\gemini-code-1798476444710.json` (`28` APAC new + upgrade targets)
- `c:\Users\HP\Downloads\gemini-code-1798476452241.json` (`29` NA upgrade targets)
- `c:\Users\HP\Downloads\gemini-code-1798476461459.json` (`27` NA upgrade targets)

## 2. Live URL Probe Summary (`tools/probe_batch.py`)

Strict verified TLS only — zero TLS overrides, zero `403`/CAPTCHA/anti-bot bypasses.

| Status / Reason | Count | Share |
|---|---:|---:|
| Verified live `HTTP 200` (`ok=True`) | **187** | 69.8% |
| Failed / skipped total | **81** | 30.2% |
| — `HTTP 403` | 32 | 11.9% |
| — `TLS/SSL error` | 24 | 9.0% |
| — `Timeout` | 16 | 6.0% |
| — `HTTP 202` | 4 | 1.5% |
| — `HTTP 200` (`ok=False` / stub) | 3 | 1.1% |
| — `HTTP 404` | 1 | 0.4% |
| — `HTTP 307` | 1 | 0.4% |
| **Total unique URLs probed** | **268** | **100.0%** |

## 3. Before / After Global Metrics

| Metric | Post-Wave 7A | Post-Wave 7B | Delta |
|---|---:|---:|---:|
| Total researcher records | 55,730 | **57,949** | **+2,219** |
| Unique personal links | 17,073 | **18,511** | **+1,438** |
| Country/territory shapes | 177 | **179** | **+2** (`IDN`, `NZL` in `astro`) |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** (`149` rs/eu, `38` sat/eu unchanged) |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | — | **11** | review list below |

Role breakdown (post-Wave 7B):
`staff=21,359`, `emeritus=1,213`, `researcher=10,697`, `postdoc=5,944`, `student=11,532`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+2` Vietnamese strings added to `i18n/en.json`); `4,252` Vietnamese strings without English.

## 4. Cleanup & Build Fixes Applied

- `scratch/dedup_wave7b.py`: updated to enforce per-unit deduplication across `p:`, `pp:`, `x:`, and `xx:` (keeping `p:`/`pp:` priority over `x:`/`xx:`). Removed 2 intra-unit duplicates in `countries/CAN/bc_prairies.txt` (`xx: Elizabeth Griffin`, `xx: Jacques Vallée`, both already present in `p:`).
- `countries/KOR/institutes.txt`: removed noisy `Kyung Hee University` block (`sample=Radio Astronomy`) during cleanup, leaving **19 net new** `astro/apac` institutions; replaced unused `@city yongin | Yongin | 127.18, 37.24` with `@city daejeon | Daejeon | 127.38, 36.35` so `KAIST` resolves cleanly.
- Verified zero missing/unused `@city` declarations in `MEX`, `NZL`, `TWN`, and `USA`.
- Ran `node tools/merge_country.cjs countries AUS CAN CHN IDN IND JPN KOR MEX NZL TWN USA`, `node build.cjs`, `node tools/audit.cjs`, synced `source/dist/` to `atlas/`, removed `source/dist/`, and ran `node tools/verify_atlas.cjs` → **`verify_atlas PASSED.`**

## 5. Country-Level `verify_atlas` Results (11 Touched `astro` Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `astro/AUS` | 7 | 622 | 100.0% | 0.0% |
| `astro/CAN` | 49 | 899 | 78.9% | 21.1% |
| `astro/CHN` | 4 | 387 | 100.0% | 0.0% |
| `astro/IDN` *(new)* | 1 | 17 | 100.0% | 0.0% |
| `astro/IND` | 10 | 639 | 100.0% | 0.0% |
| `astro/JPN` | 12 | 483 | 100.0% | 0.0% |
| `astro/KOR` | 3 | 26 | 100.0% | 0.0% |
| `astro/MEX` | 30 | 694 | 73.1% | 26.9% |
| `astro/NZL` *(new)* | 1 | 3 | 100.0% | 0.0% |
| `astro/TWN` | 1 | 64 | 100.0% | 0.0% |
| `astro/USA` | 322 | 7,682 | 84.4% | 15.6% |

## 6. Institutions Added & Expanded

### 19 Net New `astro/apac` Institutions

*(20 written by `process_wave7b_astro.py` with `713` raw people; `Kyung Hee University` [`16` noisy entries] subsequently removed.)*

- **JPN (7):** University of Tsukuba — Theoretical Astrophysics Group (`55`), Rikkyo University — Dept. of Physics (`45`), ISAS / JAXA — Space Astronomy & Astrophysics (`32`), Nagoya University — Division of Particle & Astrophysical Science (`23`), Kobe University — Planetary & Astrophysics (`23`), Kagoshima University — Astrophysics Group / AGARC (`23`), Hokkaido University — Dept. of Cosmosciences (`15`)
- **IND (6):** Tata Institute of Fundamental Research (TIFR) — Dept. of Theoretical Physics (`111`), National Institute of Science Education and Research (NISER) — School of Physical Sciences (`44`), IISER Pune — Physics / Astrophysics & Cosmology (`40`), Aryabhatta Research Institute of Observational Sciences (ARIES) (`39`), International Centre for Theoretical Sciences (ICTS-TIFR) (`35`), BITS Pilani — Dept. of Physics (`27`)
- **AUS (3):** University of Adelaide — School of Physics, Chemistry and Earth Sciences (`78`), UNSW Sydney — School of Physics (`72`), University of Southern Queensland (UniSQ) — Centre for Astrophysics (`10`)
- **IDN (1, new country shape):** Institut Teknologi Bandung (ITB) — Astronomy Study Program / Bosscha Observatory (`17`)
- **KOR (1):** KAIST — Dept. of Physics (Astrophysics & Cosmology) (`5`)
- **NZL (1, new country shape):** University of Auckland — Te Pūnaha Ātea / Dept. of Physics (Astrophysics & Cosmology) (`3`)

Count check: `7 (JPN) + 6 (IND) + 3 (AUS) + 1 (IDN) + 1 (KOR) + 1 (NZL) = 19` net new institutions.

### 39 Expanded `astro/na+apac` Institutions (`+1,524` raw people, `+12` URLs, `-72` root URLs)

Largest additions:
- `USA`: Caltech PMA (`+306`, `-3` roots), STScI (`+164`), Virginia Tech Dept. of Physics (`+154`), Duke University Dept. of Physics (`+149`), University of Delaware — Bartol (`+110`, `-7` roots), University of Kansas (`+88`, `-1` root), UW–Madison Dept. of Astronomy (`+74`, `-3` roots), CfA Harvard & Smithsonian (`+50`, `-1` root), NMSU Dept. of Astronomy (`+26`, `-4` roots), UCSB Physics & KITP (`+23`, `-3` roots), UIUC (`+21`, `-3` roots), JPL (`+12`, `-1` root), UCSC (`+10`), Indiana (`+4`, `-5` roots), UC Irvine (`+3`), Syracuse (`+3`, `-5` roots), LBNL (`+1`)
- `MEX`: UNAM Ensenada / OAN (`+140`, `-2` roots), Guanajuato (`+0`, `-5` roots), IA-UNAM CDMX (`+0`, `-1` root)
- `IND`: NCRA-TIFR (`+78`, `-1` root), Raman Research Institute (`+39`)
- `CAN`: NRC Herzberg (`+20`), UBC (`+13`), SNOLAB (`+8`, `-4` roots)
- `CHN`: USTC Dept. of Astronomy (`+14`), Nanjing University (`+10`), PKU KIAA (`+4`, `-1` root)
- URL-only / root-URL fixes (`+0` people): SNU (`-1`), ASIAA (`-1`), UChicago (`-6`), Notre Dame (`-3`), CU Boulder (`-1`), NASA GSFC (`-1`), SETI (`-1`), JHU APL (`-1`), ANL (`-4`), LLNL (`-2`), UCF (`-1`)

## 7. Explicit Scope Caveat (Spot-Check Findings)

Post-merge spot-checks confirmed that **several newly added/expanded entries were extracted from whole-department Physics, Chemistry, or Earth Sciences directories** rather than astronomy-only rosters. Raw counts therefore overstate pure astrophysics headcount at these units:

- **Broader-than-astro `APAC` directories:**
  - `University of Adelaide — School of Physics, Chemistry and Earth Sciences` (`78` people; includes chemists such as Andrew Abell)
  - `UNSW Sydney — School of Physics` (`72` people; includes condensed matter physicists such as Adam Micolich, Alexander Hamilton)
  - `TIFR — Dept. of Theoretical Physics` (`111` people; includes string theory, HEP, condensed matter such as Kedar S. Damle, Saumen Datta)
  - `ICTS-TIFR` (`35` people; includes probability/math/fluid mechanics such as Siva Athreya, Anirban Basak, Riddhipratim Basu)
  - `IISER Pune — Physics` (`40`), `NISER — School of Physical Sciences` (`44`), `BITS Pilani — Dept. of Physics` (`27`), `Rikkyo — Physics/ITP` (`45`), `Kobe — Physics/Planetary` (`23`)
- **Broader-than-astro `NA` expansions:**
  - `Caltech PMA` (`+306`), `Virginia Tech — Dept. of Physics` (`+154`), `Duke University — Dept. of Physics` (`+149`), `University of Delaware — Bartol / Physics & Astronomy` (`+110`)
- **Clean pure-astronomy / astrophysics rosters verified in spot-check:**
  - `APAC`: `Tsukuba CCS` (`55`), `ISAS/JAXA Space Astronomy` (`32`), `ARIES` (`39`), `Kagoshima AGARC` (`23`), `Nagoya Astro` (`23`), `ITB Bandung` (`17`), `Hokkaido Cosmosciences` (`15`), `UniSQ Centre for Astrophysics` (`10`), `KAIST Astro` (`5`), `Auckland Astronomy/Astrophysics` (`3`), `NCRA-TIFR` (`99`), `RRI` (`49`)
  - `NA`: `STScI`, `UNAM Ensenada`, `UW–Madison Astro`, `CfA`, `NMSU Astro`, `NRC Herzberg`

### Subset Near-Duplicates Remaining in `AUDIT-REPORT.md` (`11` total)

Nickname-vs-formal-name pairs across merged sources remain flagged for future cleanup (no hard errors):
- `astro/CAN`: CITA — `"Aris Lalakos"` vs `"Aretaios (Aris) Lalakos"`; UBC — `"Van Waerbeke"` vs `"Ludovic Van Waerbeke"`
- `astro/USA`: UC Santa Cruz — `"Evan Davis"` vs `"Christopher Evan Davis"`; Caltech PMA — `"Jim Fuller"` vs `"James (Jim) Fuller"`, `"Bruce Berriman"` vs `"Graham (Bruce) Berriman"`, `"Davy Kirkpatrick"` vs `"Joseph (Davy) Kirkpatrick"`; University of Kansas — `"Kim Conger"` vs `"Kimberly (Kim) Conger"`
- `astro/DEU` (2), `astro/POL` (1), `astro/GBR` (1) (unchanged pre-existing entries)

## 8. `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md` (note: `astro/world` deduplicated total is `24,433`; sum of EU+NA+APAC regional uniques is `24,445`):

| Region | Unique People | Active Inst. | Benchmark | Coverage | Gap to 80% |
|---|---:|---:|---:|---:|---:|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **0** *(target met)* |
| `astro/na` | 9,151 | 401 | 11,500 | **79.6%** | **49** *(target: 9,200)* |
| `astro/apac` | 2,237 | 41 | 7,500 | **29.8%** | **3,763** *(target: 6,000)* |
| **Combined `EU+NA+APAC`** | **24,445** | **839** | **34,000** | **71.9%** | **2,755** *(target: 27,200)* |

To reach **80% combined `EU+NA+APAC`** (`27,200` people) without inflating non-astro physics departments, the remaining gap is **2,755** pure astronomy/astrophysics researchers — primarily from **China** (CAS observatories whose sites timed out in Wave 7B: SHAO, PMO, YNAO, TDLI/SJTU), **Japan**, **South Korea**, **Taiwan**, **India**, and **Australia** (CSIRO Astronomy & Space Science / remaining observatories), plus **49** people to cross 80% in `astro/na`.
