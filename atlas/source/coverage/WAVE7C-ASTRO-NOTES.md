# Wave 7C — Astronomy & Astrophysics (`astro/apac`) Ingestion Notes

Date: 2026-12-29
Scope: 2 user-provided Gemini Web JSON batches (`59` unique APAC targets, `109` unique URL probes; `0` overlap with Wave 7B URLs) across 12 ISOs (`AUS`, `CHN`, `IND`, `JPN`, `KAZ`, `KOR`, `MYS`, `NZL`, `SGP`, `THA`, `TWN`, `VNM`), resulting in updates across **9** `astro` country folders (`AUS`, `CHN`, `IND`, `JPN`, `KOR`, `SGP`, `THA`, `TWN`, `VNM`, with `SGP` and `THA` added as new `astro` countries).

## 1. Input Batches

- `c:\Users\HP\Downloads\gemini-code-1798477444159.json` (`30` new APAC targets: `CHN`: 10, `JPN`: 10, `KOR`: 10)
- `c:\Users\HP\Downloads\gemini-code-1798477562997.json` (`29` APAC targets: `27` new, `2` VNM upgrades; `IND`: 10, `AUS`: 5, `TWN`: 4, `VNM`: 3, `NZL`: 2, `SGP`: 2, `MYS`: 1, `KAZ`: 1, `THA`: 1)

## 2. Live URL Probe Summary (`tools/probe_batch.py`)

Strict verified TLS only — zero TLS overrides, zero `403`/CAPTCHA/anti-bot bypasses.

| Status / Reason | Count | Share |
|---|---:|---:|
| Verified live `HTTP 200` (`ok=True`) | **76** | 69.7% |
| Failed / skipped total | **33** | 30.3% |
| — `HTTP 403` | 12 | 11.0% |
| — `TLS/SSL error` | 11 | 10.1% |
| — `HTTP 200` (stub/small) | 4 | 3.7% |
| — `Timeout` | 3 | 2.8% |
| — `DNS error` | 2 | 1.8% |
| — `HTTP 404` | 1 | 0.9% |
| **Total unique URLs probed** | **109** | **100.0%** |

## 3. Before / After Global Metrics

| Metric | Post-Wave 7B | Post-Wave 7C | Delta |
|---|---:|---:|---:|
| Total researcher records | 57,949 | **59,033** | **+1,084** |
| Unique personal links | 18,511 | **19,299** | **+788** |
| Field/country JSON files | 179 | **181** | **+2** (`astro/SGP`, `astro/THA`) |
| SVG country shapes | 179 | **179** | **+0** (`SGP`, `THA` already in other fields) |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** (`149` rs/eu, `38` sat/eu unchanged) |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | 11 | **11** | **+0** |

Role breakdown (post-Wave 7C):
`staff=21,570`, `emeritus=1,213`, `researcher=11,453`, `postdoc=5,994`, `student=11,599`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+0`); `4,252` Vietnamese strings without English.

## 4. Extractor Fixes & Verification

- Dry-run inspection prevented 3 issues before writing DSL:
  - Added targeted DOM selectors in `scratch/process_wave7c_astro.py` for `a.box-title` (IHEP PA / UCAS links), `a[href*="/faculty_members/"]` & `.member__content__gridFlex` (ICRR / Super-K), `td.name` tables (RESCEU), `td strong` + `dr.ntu.edu.sg` cards (NTU SPMS), `li.name` (IBS CTPU / CUP), `.faculty-content h1.card-title` (NCU Physics), and `a[href*="/portfolio-item/"][title]` (NYCU Physics), raising recovery from `8` → `17` new institutions (`+718` → `+1,084` raw people).
  - Restricted `mode == "new"` fallback matching to `how == "exact"` so distinct institutes (`ICRR`, `RESCEU`, `YITP`, `Kwasan and Hida Observatories`) were written as independent `@inst` records rather than folded into `UTokyo / Kyoto Dept. of Astronomy`.
  - Added `SKIP_IDS = {"ASTRO_JPN_KGU_ASTRO", "ASTRO_AUS_UOW_PHYS"}` (Kwansei table listed Global Englishes faculty; UOW included medical radiation physics) and stripped academic prefixes (`. . Dr.`, `Prof.`) plus non-person labels (`team`, `appointments`).
- Preflight: `TOTAL HARD PREFLIGHT ERRORS: 0`; missing `@city` check: `0` missing across all 9 touched ISOs.
- Built, audited (`0 errors`), synced `source/dist/` → `atlas/`, deleted `source/dist/`, ran `node tools/verify_atlas.cjs --check astro/AUS,astro/CHN,astro/IND,astro/JPN,astro/KOR,astro/SGP,astro/THA,astro/TWN,astro/VNM` → **`verify_atlas PASSED.`**

## 5. Country-Level `verify_atlas` Results (9 Touched `astro` Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `astro/AUS` | 8 | 1,076 | 100.0% | 0.0% |
| `astro/CHN` | 7 | 551 | 100.0% | 0.0% |
| `astro/IND` | 11 | 666 | 100.0% | 0.0% |
| `astro/JPN` | 18 | 713 | 100.0% | 0.0% |
| `astro/KOR` | 5 | 72 | 100.0% | 0.0% |
| `astro/SGP` *(new in `astro`)* | 1 | 47 | 100.0% | 0.0% |
| `astro/THA` *(new in `astro`)* | 1 | 48 | 100.0% | 0.0% |
| `astro/TWN` | 3 | 130 | 100.0% | 0.0% |
| `astro/VNM` | 2 | 9 | 100.0% | 0.0% |

## 6. Institutions Added & Expanded

### 17 New `astro/apac` Institutions (`+1,082` raw people)

- **AUS (1):** ASTRO 3D — ARC Centre of Excellence for All Sky Astrophysics in 3 Dimensions (`454`)
- **CHN (3):** Institute of High Energy Physics (IHEP), CAS — Particle Astrophysics Division (`104`), Institute of Theoretical Physics (ITP), CAS (`54`), Shandong University (Weihai) — Institute of Space Sciences (`6`)
- **JPN (6):** Kyoto University — Yukawa Institute for Theoretical Physics (YITP) (`101`), Kyoto University — Kwasan and Hida Observatories (`44`), University of Tokyo — Research Center for the Early Universe (RESCEU) (`40`), University of Tokyo — Institute for Cosmic Ray Research (ICRR) (`37`), Osaka Metropolitan University — Dept. of Physics (`5`), Aoyama Gakuin University — Dept. of Physical Sciences (`3`)
- **KOR (2):** Institute for Basic Science (IBS) — Center for Underground Physics (CUP) (`27`), Institute for Basic Science (IBS) — Center for Theoretical Physics of the Universe (CTPU) (`19`)
- **TWN (2):** National Central University (NCU) — Dept. of Physics (`41`), National Yang Ming Chiao Tung University (NYCU) — Institute of Physics (`25`)
- **IND (1):** IISER Thiruvananthapuram — School of Physics (`27`)
- **SGP (1, new in `astro`):** Nanyang Technological University (NTU) — School of Physical and Mathematical Sciences (Physics) (`47`)
- **THA (1, new in `astro`):** Chulalongkorn University — Dept. of Physics (`48`)

Count check: `1 (AUS) + 3 (CHN) + 6 (JPN) + 2 (KOR) + 2 (TWN) + 1 (IND) + 1 (SGP) + 1 (THA) = 17` new institutions.

### 2 Expanded `VNM` Units (`+2` people, `-1` root URL)

- `USTH — Department of Space and Earth Sciences` (`+2`)
- `IFIRSE / ICISE — Simons Astro-Physics Group at ICISE (SAGI)` (`+0`, `-1` root URL)

### Skipped / Noisy / Unparsed Targets (`40` of `59`)

- `18` targets had zero `HTTP 200` pages (incl. `NSSC CAS`, `Beihang`, `SCU`, `KNU Astro`, `IMSc`, `OzGrav`, `Newcastle`, `UWA`, `AUT IRASR`, `Otago`, `NUS`, `VNSC`, `NCKU`, `FAI Kazakhstan`).
- `2` targets explicitly guarded/skipped (`ASTRO_JPN_KGU_ASTRO`, `ASTRO_AUS_UOW_PHYS`).
- `20` live `HTTP 200` targets yielded `< 3` extracted people with current selectors (JS-rendered or custom DOM, e.g., `SUSTech`, `DU_PA`, `POSTECH`, `UNIST`, `KU_PHYS`, `HYU`, `EWHA`, `IITR/G/D`, `IIST_ESS`, `SINP_APC`, `NSYSU`, `USM`, `NAOJ_CFCA`, `KEK_QUP`, `TMU`, `GXU`, `CCNU`, `Nankai`).

## 7. Explicit Scope & Overlap Caveats

1. **Cross-institution overlap (properly deduplicated by `audit.cjs`):** `astro/apac` unique people rose `+988` (`2,237 → 3,225`) vs `+1,084` raw additions (~`96` people overlap across centres and home universities, primarily **ASTRO 3D** members who are already listed at `ANU`, `ICRAR`, `Sydney`, `Swinburne`, `Adelaide`, or `UNSW`).
2. **Broader-than-astro Physics directories:** Just like Wave 7B, several new Wave 7C entries come from whole-department Physics/Theoretical Physics rosters rather than pure astronomy rosters:
   - `YITP` (`101`, includes string theory, condensed matter, quantum info), `ITP CAS` (`54`), `Chulalongkorn Physics` (`48`), `NTU SPMS Physics` (`47`), `NCU Physics` (`41`), `IISER Thiruvananthapuram Physics` (`27`), `NYCU Physics` (`25`).
3. **Clean pure-astronomy / astrophysics / cosmology rosters:**
   - `ASTRO 3D` (`454`), `IHEP CAS — Particle Astrophysics` (`104`), `Kwasan and Hida Observatories` (`44`), `RESCEU` (`40`), `ICRR` (`37`), `IBS CUP` (`27`), `IBS CTPU` (`19`), `SDU Weihai ISS` (`6`), `USTH` (`+2`), `IFIRSE/SAGI` (`-1` root).
4. **Minor formatting note:** 1 NTU SPMS name has an embedded comma (`Ee Min, Elbert Chia`, from a multi-comma raw display string); harmless for build/verify, flagged for optional cleanup.

## 8. `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md` (note: `astro/world` deduplicated across regions is `25,361`; sum of EU+NA+APAC regional uniques is `25,433`):

| Region | Unique People | Active Inst. | Benchmark | Coverage | Gap to 80% |
|---|---:|---:|---:|---:|---:|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **0** *(target met)* |
| `astro/na` | 9,151 | 401 | 11,500 | **79.6%** | **49** *(target: 9,200)* |
| `astro/apac` | 3,225 | 58 | 7,500 | **43.0%** | **2,775** *(target: 6,000)* |
| **Combined `EU+NA+APAC`** | **25,433** | **856** | **34,000** | **74.8%** | **1,767** *(target: 27,200)* |

Progress over Wave 7B → 7C:
- `astro/apac` jumped **`29.8% → 43.0%`** (**+13.2 pp**).
- Combined `EU+NA+APAC` jumped **`71.9% → 74.8%`** (**+2.9 pp**), leaving only **1,767** people to hit the **80% (`27,200`)** raw milestone (and **49** people to cross 80% in `astro/na`).
