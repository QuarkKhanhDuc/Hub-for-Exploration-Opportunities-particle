# Wave 5E Notes — Bulk Lossless Upgrade of 55 Fresh NA & EU Targets

Date: 2026-12-28
Inputs: 3 Gemini Web JSON files (`1798463603531.json`, `1798463612995.json`, `1798463621789.json` → 82 raw, **27 exact duplicates already probed in Wave 5D skipped**, **55 fresh unique targets probed**).
Pipeline: `tools/probe_batch.py` (16 workers, strict verified TLS) → lossless upgrade (`apply_wave5e_upgrades.py`) → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global Before / After Metrics

| Metric | Post-Wave 5D | Post-Wave 5E | Delta |
|---|---:|---:|---:|
| Total records | 55,583 | **55,583** | **0 (100% lossless)** |
| Unique personal links | 16,855 | **16,926** | **+71** |
| Bare root URLs replaced in DSL | — | **448** | **-448** |
| Institutions upgraded | — | **31** (`10` earth, `21` rs) | **+31** |
| `unknown` / `emeritus` / `guest` / `tech` | 2,253 / 1,213 / 2,306 / 2,647 | unchanged | **0** |
| Hard audit errors | 0 | **0** | 0 |

## 2. Priority Regions Root URL % & Profile % Improvement

| Field | Region | Unique People | `profile` % (5D → 5E) | Root URL % (5D → 5E) | Cumulative since 4C |
|---|---|---:|---:|---:|---:|
| `rs` | `na` | 3,807 | 5.5% → **6.4%** | 40.7% → **36.6%** | `56.1% → 36.6%` (**-19.5 pp**) |
| `earth` | `na` | 8,015 | 4.5% → **4.9%** | 24.3% → **22.3%** | `33.2% → 22.3%` (**-10.9 pp**) |

## 3. Top 20 Upgraded Institutions (of 31 Total)

| Field/ISO | Institution | Root URLs Fixed | Profiles Added | Match |
|---|---|---:|---:|---|
| `earth/USA` | Western Kentucky University — Department of Earth, E | 19 | +13 | `exact` |
| `earth/USA` | University of Utah — Geology & Geophysics + Atmosphe | 23 | +8 | `exact` |
| `rs/USA` | South Dakota State University (SDSU) — GSCE & Image  | 20 | +10 | `exact` |
| `rs/USA` | University of Kansas — Center for Remote Sensing and | 17 | +13 | `exact` |
| `earth/USA` | University of North Dakota — Geology & Atmospheric S | 22 | +7 | `exact` |
| `earth/CAN` | University of Guelph | 19 | +7 | `substr` |
| `rs/USA` | University of Georgia (UGA) — Center for Geospatial  | 17 | +7 | `exact` |
| `earth/USA` | Smithsonian National Museum of Natural History (NMNH | 22 | +2 | `exact` |
| `earth/USA` | Saint Louis University — Department of Earth, Enviro | 22 | +0 | `exact` |
| `earth/USA` | San Diego State University (SDSU) — Department of Ea | 21 | +0 | `exact` |
| `earth/USA` | University of Hawaiʻi at Mānoa — School of Ocean and | 21 | +0 | `exact` |
| `rs/USA` | Duke University — Nicholas School of the Environment | 17 | +3 | `exact` |
| `rs/USA` | University of Miami — Rosenstiel School & CSTARS | 20 | +0 | `exact` |
| `earth/USA` | Desert Research Institute (DRI) | 20 | +0 | `exact` |
| `rs/CAN` | McGill University — Geography (ARSL / Polar RS) & At | 17 | +2 | `exact` |
| `rs/USA` | Georgia Institute of Technology (Georgia Tech) — EAS | 19 | +0 | `exact` |
| `earth/USA` | Colorado State University (CSU) — Atmospheric Scienc | 18 | +0 | `exact` |
| `rs/USA` | University of Illinois Urbana-Champaign (UIUC) — GGI | 17 | +0 | `exact` |
| `rs/USA` | Virginia Tech — CEARS, Forest Resources (FREC) & Geo | 17 | +0 | `exact` |
| `rs/CAN` | INRS — Centre Eau Terre Environnement (TENOR Remote  | 16 | +0 | `exact` |

## 4. Honest Notes

- **27/82 duplicate entries skipped** (already probed in Wave 5D).
- **8 HTTP 200 EU targets unmatched** to existing `@inst` headers (`UBS LGO`, `Lyon 2 EVS`, `ENPC HM&Co`, `HEIG-VD INSIT`, `SGGW`, `ULodz`, `ISAE-ENSMA`, `UJM LabHC` — thesis/grant buckets).
- **15 failed probes** (strict verified TLS / HTTP 403 / timeout; never bypassed):

| Target ID | Field/ISO | Error | Attempted URL |
|---|---|---|---|
| `RS_USA_UVA_EVSC` | `rs/USA` | `HTTP 403` | https://evsc.as.virginia.edu/faculty |
| `RS_MEX_CINVESTAV_MERIDA` | `rs/MEX` | `HTTP 403` | https://www.cinvestav.mx/merida/recursos-del-mar/investigacion/directorio-de-investigacion |
| `RS_USA_ORNL_DAAC` | `rs/USA` | `HTTP 403` | https://www.earthdata.nasa.gov/centers/ornl-daac/people |
| `EARTH_CAN_BROCK_EARTH` | `earth/CAN` | `HTTP 403` | https://brocku.ca/mathematics-science/earth-sciences/directory/ |
| `EARTH_USA_UO_EARTH` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://cas.uoregon.edu/directory/earth-sciences-faculty |
| `EARTH_USA_BROWN_DEEPS` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://deeps.brown.edu/people/faculty |
| `EARTH_USA_WILLIAMS_GEO` | `earth/USA` | `HTTP 403` | https://hub.williams.edu/geosciences/faculty-staff/ |
| `EARTH_USA_UCR_EPS` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://epsci.ucr.edu/faculty |
| `RS_FRA_UPEC_LISA` | `rs/FRA` | `URLError: timed out` | https://lisa.u-pec.fr/en/composition-sp-7851/userslist/Annuaire.html |
| `RS_GRC_HAROKOPIO_GEO` | `rs/GRC` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://geo.hua.gr/en/personnel/ |
| `RS_GBR_HULL_EEI` | `rs/GBR` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.hull.ac.uk/research/institutes/energy-and-environment-institute/our-people |
| `RS_DEU_HU_PIK` | `rs/DEU` | `URLError: [SSL: SSLV3_ALERT_HANDSHAKE_FAILURE] sslv3 alert handshake failure (_ssl.c:1006)` | https://www.geographie.hu-berlin.de/en/Members-en |
| `RS_POL_POLSL_GLIWICE` | `rs/POL` | `URLError: timed out` | https://www.polsl.pl/rg3/pracownicy/ |
| `SAT_FRA_FEMTO_ST` | `sat/FRA` | `HTTP 403` | http://teams.femto-st.fr/equipe-ohms/en |
| `SAT_FRA_UTC_HEUDIASYS` | `sat/FRA` | `HTTP 403` | https://www.hds.utc.fr/recherche/equipes-de-recherche/cid-connaissances-incertitudes-donnees/ |

## 5. Verification

- `HARD PREFLIGHT ERRORS: 0` across all 11 modified DSL files.
- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `55,583` records, `16,926` unique personal links, `unknown` held at `2,253`.
- `node tools/verify_atlas.cjs --check rs/CAN,rs/FRA,rs/GRC,rs/POL,rs/PRT,rs/USA,earth/CAN,earth/USA`: **PASSED**.
