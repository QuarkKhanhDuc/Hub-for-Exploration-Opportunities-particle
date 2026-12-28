# Wave 4A — APAC Expansion (All 4 Fields) & EU GFZ Hygiene Notes

Added on **2026-12-28** to target the largest structural gap among the three priority regions (`EU`, `NA`, `APAC`): expanding `APAC` across all four research fields (`astro`, `earth`, `rs`, `sat`) plus a targeted `EU` `staff` hygiene fix for GFZ Potsdam (`earth/DEU`).

**Zero** new `registry_bucket` entries were created; every added record was deterministically parsed from live HTTP `200` official institutional staff directories with strict role hygiene (excluding emeritus, retired, honorary, visiting/guest, and pure administrative/technical staff).

## Before / After Summary (`AUDIT-REPORT.md`)

| Field | Region | Countries | Active inst. | Unique people | Confirmed supervisors (`staff`) | `profile` % | Root URL % |
|---|---|---:|---:|---:|---:|---:|---:|
| `astro` | `apac` | 6 → **7** | 8 → **11** | 397 → **820** (+423, +106.5%) | 116 → **211** (+95) | 73.1% → **71.9%** | 0.0% → **0.1%** |
| `earth` | `apac` | 4 → **6** | 6 → **9** | 211 → **451** (+240, +113.7%) | 132 → **256** (+124) | 78.7% → **88.0%** | 0.0% → **0.0%** |
| `rs` | `apac` | 1 → **2** | 1 → **2** | 18 → **44** (+26, +144.4%) | 18 → **29** (+11) | 0.0% → **0.0%** | 0.0% → **0.0%** |
| `sat` | `apac` | 1 → **3** | 1 → **3** | 18 → **56** (+38, +211.1%) | 18 → **56** (+38) | 0.0% → **46.4%** | 0.0% → **0.0%** |
| **APAC Total** | **all 4** | — | 16 → **25** (+9) | 644 → **1,371** (+727, +112.9%) | 284 → **552** (+268, +94.4%) | — | — |
| `earth` | `eu` | 24 → **24** | 92 → **92** | 6,544 → **6,557** (+13 net) | 2,084 → **2,097** (+13 net) | 58.3% → **58.4%** | 0.0% → **0.0%** |

- Global build totals: **53,813** records (**15,491** personal links), `unknown` roles unchanged at **2,253**, **0** hard errors, **4** subset near-duplicates (down from 5), **0** programme institution name variants.
- English i18n: added **63** Wave 4A translation keys to `i18n/en.json` (`20,547 → 20,610` total entries).

## Added / Upgraded Institutions

| Field | Country | Action | Institution | Records | Source & Scope |
|---|---|---|---|---:|---|
| `astro` | `AUS` | **ADD** | ICRAR — International Centre for Radio Astronomy Research (UWA & Curtin) | **136** (2 units) | `icrar.org/about/our-people/researchers/` (65) + `research-students/` (71) with `icrar.org/people/` profile links; excl. emeritus/visiting/admin. `AUS` total: `275`. |
| `astro` | `CHN` | **NEW** | Peking University — Kavli Institute for Astronomy and Astrophysics (KIAA) | **171** (2 units) | `kiaa.pku.edu.cn` (40 faculty + 131 postdoctoral research fellows). |
| `astro` | `CHN` | **NEW** | Tsinghua University — Department of Astronomy (DoA) | **120** (2 units) | `astro.tsinghua.edu.cn` (20 faculty + 100 PhD students). `CHN` total: `291`. |
| `earth` | `JPN` | **ADD** | The University of Tokyo — Department of Earth and Planetary Science (EPS) | **136** (5 units) | `eps.s.u-tokyo.ac.jp/en/member_en/` (active faculty across 5 groups; 30 leaked Technical Staff / Professor Emeritus rows removed during audit). `JPN` total: `197` (incl. `ERI` 61; 32 cross-group overlaps deduplicated in unique counts). |
| `earth` | `TWN` | **NEW** | Academia Sinica — Institute of Earth Sciences (IES) | **125** (1 unit) | `earth.sinica.edu.tw/en/member/` (research fellows, research/project scientists, postdocs w/ `detail/` links; excl. honorary/admin/visiting). |
| `earth` | `IND` | **NEW** | Indian Institute of Science (IISc) — Centre for Earth Sciences (CEaS) | **11** (1 unit) | `ceas.iisc.ac.in/faculty/` (active permanent faculty). |
| `rs` | `IND` | **NEW** | IIT Bombay — Centre of Studies in Resources Engineering (CSRE) | **26** (2 units) | `csre.iitb.ac.in` (`div#present` 11 active faculty excl. Former/Retired + 15 PhD students). |
| `sat` | `IND` | **NEW** | IIT Bombay — Department of Aerospace Engineering | **26** (1 unit) | `aero.iitb.ac.in` (core faculty w/ profile links; excl. adjunct/visiting/emeritus). |
| `sat` | `SGP` | **NEW** | Nanyang Technological University (NTU) — Satellite Research Centre (SaRC) | **12** (1 unit) | `ntu.edu.sg/sarc/about-us/faculty-directory` (active faculty). |
| `earth` | `DEU` | **HYGIENE** | GFZ Helmholtz Centre for Geosciences (Potsdam) | **+21** `staff` | Inserted 21 confirmed Section Heads as `Giáo sư; trưởng ban (Professor; Section Head)` (`DEU` compiled: `1,942`; `earth/eu` net `+13` unique / `+13` `staff` after deduplication). |

## Map Geometry Update (`countries.geojson`)

- Added Singapore (`SGP`) as feature #179 in `atlas/source/countries.geojson` (Natural Earth 1:110m previously omitted `SGP`, causing `Error: Missing map coordinates: SGP` during `build.cjs`).
- Properties: `ADM0_A3: "SGP"`, `ISO_A3: "SGP"`, `ISO_A2: "SG"`, `ISO_N3: "702"`, `NAME: "Singapore"`, `NAME_EN: "Singapore"`, `NAME_VI: "Singapore"`, `CONTINENT: "Asia"`, `REGION_UN: "Asia"`, `SUBREGION: "South-Eastern Asia"`, `LABEL_X: 103.82`, `LABEL_Y: 1.35`.
- Geometry: clockwise `Polygon` (`signedArea = -0.06345`, matching `BRN`/`LUX`/`MLT` D3 spherical winding) spanning `103.60–104.04°E, 1.25–1.47°N`.
- Verified rendered attributes: `data-reg="apac"`, `data-lp-apac="532.8,393.8,0.7"`, valid non-empty `data-d-apac`/`data-d-world`/`data-detail`, and `sat/SGP.json` `city.point = [380, 248.3]`. Unlocks future `earth/SGP` and `rs/SGP` additions.

## Data-Hygiene Fixes Caught During Wave 4A Audit

1. **`astro/AUS` (ICRAR):** `audit.cjs` flagged 10 `[LOWERCASE_NAME]` errors (`"essor Kenji Bekki"`, etc.) caused by a prefix-stripping bug on `"Professor "`. Fixed all 10 entries in `countries/AUS/institutes.txt` (`275` total retained).
2. **`earth/JPN` (UTokyo EPS):** Removed **30** leaked non-research/retired rows from the bottom of `fields/earth/countries/JPN/institutes.txt` (`4` Technical Staff linking to `staff-tech_jp`, `1` bogus `"Professor Emeritus"` header row, and `25` retired `Professor Emeritus` rows), bringing `EPS` from `166 → 136` and `JPN` from `227 → 197`. Note: `32` names in `EPS`'s Affiliated Groups also appear in `ERI` (`61`); `audit.cjs` deduplicates them cleanly in unique metrics.
3. **`earth/TWN` (Academia Sinica IES):** Cleaned leaked `"Corresponding "` badge text from `Francis T. Wu` and removed duplicate `Typhoon Corresponding Lee` (retaining `Typhoon Lee`, `detail/361`), reducing intra-institution subset near-duplicates from `5 → 4` (`126 → 125` people).

## Skipped / Unavailable APAC Official Sources (Logged Honestly)

- **TLS certificate verification failures (not bypassed):** `earthobservatory.sg` (`earth/SGP`), `SAT_JPN_UT_AERO`, `RS_AUS_UQ`, `RS_AUS_CURTIN`, `lmars.whu.edu.cn` (`rs/CHN`).
- **212-byte stub / anti-bot shell pages:** `crisp.nus.edu.sg` (`rs/SGP`), `earth/SGP` NUS page.
- **Dynamic / JS-only tables with 0 static mailtos:** `EARTH_KOR_SEES_FAC` (SNU SEES).
- **Paginated / no clean static faculty list extracted:** `SAT_IND_IIST_FAC` (IIST).
- **HTTP `404`:** `ASTRO_AUS_SWIN`, `SAT_KOR_KAIST`, `SAT_KOR_SNU`, `RS_TWN_CSRSR`, `SAT_TWN_NCU`, `RS_JPN_CERES`, `SAT_CHN_THU`.
