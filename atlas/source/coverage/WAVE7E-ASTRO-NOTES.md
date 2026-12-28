# Wave 7E — Autonomous APAC `astro` Expansion Notes

Date: 2026-12-29
Scope: 22 autonomously discovered APAC astronomy/astrophysics targets (`41` initial probes + `6` follow-up path probes; `1` duplicate probe skipped in `raw_wave7e` summary = `42` total entries) across `AUS`, `CHN` (Hong Kong mapped under `CHN` with `@city hongkong`, since `HKG` is absent from `countries.geojson`), `IND`, `JPN`, `NZL`, `THA`, and `TWN`. Resulted in **4** new institutions across **3** touched folders (`CHN`, `IND`, `TWN`).

## 1. Live URL Probe Summary (`tools/probe_batch.py`)

Strict verified TLS only — zero TLS overrides, zero `403`/CAPTCHA/anti-bot bypasses.

| Status / Reason | Count | Share |
|---|---:|---:|
| Verified live `HTTP 200` (`ok=True`) | **8** | 19.0% |
| Failed / skipped total | **34** | 81.0% |
| — `HTTP 404` *(unverified subpath guesses)* | 15 | 35.7% |
| — `HTTP 403` *(strictly respected, no bypass)* | 10 | 23.8% |
| — `TLS/SSL error` *(strictly respected)* | 5 | 11.9% |
| — `Timeout` | 3 | 7.1% |
| — `DNS error` | 1 | 2.4% |
| **Total entries in `raw_wave7e/summary.json`** | **42** | **100.0%** |

*(5 additional follow-up path probes failed in `raw_wave7e_extra` — `SNBNCBS` HTTP 500, `CUHK`/`Kyoto DoA`/`UTokyo IoA`/`NCU GIA` HTTP 404 — while `TIFR DAA`'s `people_list.html` returned live HTTP 200 with 96 mailtos and was registered into `raw_wave7e`.)*

## 2. Before / After Global Metrics

| Metric | Post-Wave 7D | Post-Wave 7E | Delta |
|---|---:|---:|---:|
| Total researcher records | 59,580 | **59,728** | **+148** |
| Unique personal links | 19,517 | **19,534** | **+17** |
| Field/country JSON files | 181 | **181** | **+0** |
| SVG country shapes | 179 | **179** | **+0** |
| `astro/apac` active institutions | 81 | **85** | **+4** |
| `astro/apac` unique people | 3,765 | **3,911** | **+146** *(~2 overlap)* |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** (`149` rs/eu, `38` sat/eu unchanged) |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | 11 | **11** | **+0** |

Role breakdown (post-Wave 7E):
`staff=21,915`, `emeritus=1,213`, `researcher=11,672`, `postdoc=6,053`, `student=11,671`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+0`); `4,253` Vietnamese strings without English.

## 3. Country-Level `verify_atlas` Results (3 Touched `astro` Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `astro/CHN` | 13 | 691 | 100.0% | 0.0% |
| `astro/IND` | 23 | 1,109 | 100.0% | 0.0% |
| `astro/TWN` | 6 | 178 | 100.0% | 0.0% |

Preflight: `TOTAL HARD PREFLIGHT ERRORS: 0`; build/audit: `0 errors`; `verify_atlas.cjs --check astro/CHN,astro/IND,astro/TWN` → **`verify_atlas PASSED.`**

## 4. All 4 New `astro/apac` Institutions (`+148` raw people)

- **IND (2):**
  - `Tata Institute of Fundamental Research (TIFR) — Department of Astronomy and Astrophysics (DAA)` (`68`, Mumbai — `https://www.tifr.res.in/~daa/people_list.html`)
  - `IIT Indore — Department of Astronomy, Astrophysics and Space Engineering (DAASE)` (`13`, Indore — `https://aase.iiti.ac.in/index.php/faculty/`)
- **CHN (1, Hong Kong under `CHN`):**
  - `The University of Hong Kong (HKU) — Department of Physics (Astronomy & Astrophysics)` (`62`, Hong Kong — `https://www.physics.hku.hk/people/academic-staff`)
- **TWN (1):**
  - `National Taiwan University (NTU) — Graduate Institute of Astrophysics & LeCosPA` (`5`, Taipei — `https://lecospa.ntu.edu.tw/people/`)

## 5. Explicit Scope Caveat & Filtering

- **Pure astronomy / astrophysics / cosmology (`3`):** `TIFR DAA` (`68`, pure astronomy & astrophysics), `IIT Indore DAASE` (`13`, pure astronomy/astrophysics/space engineering), `NTU LeCosPA` (`5`, cosmology & particle astrophysics — excluded Scientific Advisory Committee, Visiting, and Affiliate Faculty).
- **Broader-than-astro Physics department (`1`):** `HKU — Department of Physics` (`62`, whole-department roster; filtered out degree labels like `M.Phil`/`B.Sc.` and `Consultation Hours`, dropping `77 → 62` clean person names).
- **Honest blocker note:** Major Australian/Thai/NZ directories (`Monash`, `Macquarie`, `CSIRO ATNF`, `UTAS`, `NARIT`, `VUW`) returned `HTTP 403`, and `UQ`/`HRI`/`NTU Physics` hit `TLS/SSL` certificate verification failures — strictly respected without bypass. Note also why the user's Gemini Web batches achieve ~70% HTTP 200 vs 19% here: Gemini Web resolves exact live subpaths via browsing, whereas autonomous guessed subpaths hit `404` (`15/42`).

## 6. `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md` (deduplicated `astro/world` is `26,039`; sum of EU+NA+APAC regional uniques is `26,119`):

| Region | Unique People | Active Inst. | Benchmark | Coverage | Gap to 80% |
|---|---:|---:|---:|---:|---:|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **0** *(target met)* |
| `astro/na` | 9,151 | 401 | 11,500 | **79.6%** | **49** *(target: 9,200)* |
| `astro/apac` | 3,911 | 85 | 7,500 | **52.1%** *(+1.9 pp)* | **2,089** *(target: 6,000)* |
| **Combined `EU+NA+APAC`** | **26,119** | **883** | **34,000** | **76.8%** *(+0.4 pp)* | **1,081** *(target: 27,200)* |

Cumulative progress across Waves 7B → 7E (`astro/apac`):
`1,397 (18.6%)` → `2,237 (29.8%)` → `3,225 (43.0%)` → `3,765 (50.2%)` → **`3,911 (52.1%)` (+2,514 unique researchers, +33.5 pp)**.
