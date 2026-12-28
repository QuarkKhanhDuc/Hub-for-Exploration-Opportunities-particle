# Wave 5C Notes — Bulk Lossless Upgrade of 116 NA & EU Targets

Date: 2026-12-28
Inputs: 4 Gemini Web JSON batches (`gemini-code-1798458396601.json`, `1798458409246.json`, `1798458421026.json`, `1798458430468.json` → 116 unique `mode: "upgrade"` targets).
Pipeline: `tools/probe_batch.py` (16 workers, strict verified TLS) → lossless URL/profile upgrade (`apply_wave5c_upgrades.py`) → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global Before / After Metrics

| Metric | Post-Wave 5B | Post-Wave 5C | Delta |
|---|---:|---:|---:|
| Total records | 55,583 | **55,583** | **0 (100% lossless)** |
| Unique personal links | 16,533 | **16,784** | **+251** |
| Bare root URLs replaced in DSL | — | **1,369** | **-1,369** |
| Institutions upgraded | — | **66** (`8` astro, `18` earth, `31` rs, `9` sat) | **+66** |
| `unknown` / `emeritus` / `guest` / `tech` | 2,253 / 1,213 / 2,306 / 2,647 | unchanged | **0** |
| Hard audit errors | 0 | **0** | 0 |
| Subset near-dups / single-word names | 4 / 30 | 4 / 30 | 0 |

## 2. Priority Regions Root URL % & Profile % Improvement

| Field | Region | Unique People | `profile` % (5B → 5C) | Root URL % (5B → 5C) | Delta Root % |
|---|---|---:|---:|---:|---:|
| `rs` | `na` | 3,807 | 2.2% → **4.9%** (+2.7 pp) | 55.0% → **43.6%** | **-11.4 pp** |
| `earth` | `na` | 8,015 | 2.7% → **3.8%** (+1.1 pp) | 32.3% → **26.7%** | **-5.6 pp** |
| `sat` | `na` | 3,798 | 3.5% → **4.9%** (+1.4 pp) | 28.7% → **23.8%** | **-4.9 pp** |
| `astro` | `na` | 7,736 | 1.0% → 1.0% | 24.1% → **22.9%** | **-1.2 pp** |
| `rs` | `eu` | 4,404 | 72.7% → 72.7% | 3.8% → 3.8% | 0.0 pp |
| `sat` | `eu` | 3,871 | 43.9% → 43.9% | 3.5% → 3.5% | 0.0 pp |

## 3. Top 25 Upgraded Institutions (of 66 Total)

| Field/ISO | Institution | Root URLs Fixed | Profiles Added | Match |
|---|---|---:|---:|---|
| `sat/MEX` | INAOE — Instituto Nacional de Astrofísica, Óptica y  | 90 | +29 | `exact` |
| `rs/CAN` | York University — Department of Earth and Space Scie | 30 | +20 | `exact` |
| `rs/MEX` | UNAM — Centro de Investigaciones en Geografía Ambien | 36 | +13 | `exact` |
| `earth/CAN` | Université du Québec à Chicoutimi (UQAC) — CERM | 36 | +11 | `exact` |
| `earth/CAN` | Mount Royal University | 28 | +19 | `exact` |
| `earth/USA` | University of Nebraska–Lincoln — Department of Earth | 34 | +12 | `exact` |
| `sat/USA` | Penn State University — Dept. of Aerospace Engineeri | 33 | +13 | `exact` |
| `earth/CAN` | University of Saskatchewan (USask) | 35 | +11 | `exact` |
| `earth/USA` | University of Tennessee, Knoxville — Earth, Environm | 35 | +10 | `exact` |
| `earth/MEX` | UNAM — Instituto de Ciencias del Mar y Limnología (I | 44 | +0 | `exact` |
| `rs/MEX` | UNAM — LANOT (Laboratorio Nacional de Observación de | 43 | +0 | `exact` |
| `rs/CAN` | Université Laval — Sciences géomatiques (SCG), CEN & | 32 | +11 | `exact` |
| `earth/CAN` | McMaster University | 42 | +0 | `exact` |
| `earth/USA` | University of Kansas — Department of Geology | 25 | +16 | `exact` |
| `rs/USA` | University of Texas at Austin — Center for Space Res | 37 | +2 | `exact` |
| `rs/MEX` | UNAM — Instituto de Ciencias de la Atmósfera y Cambi | 34 | +4 | `exact` |
| `earth/CAN` | Université du Québec à Montréal (UQAM) | 36 | +0 | `exact` |
| `earth/MEX` | UMSNH — INICIT & INIRENA | 27 | +9 | `exact` |
| `rs/CAN` | University of Calgary — Geomatics Engineering & Geog | 29 | +6 | `exact` |
| `rs/CAN` | University of Waterloo — GEM, GIM Lab & VIP Lab | 25 | +8 | `exact` |
| `rs/MEX` | UNAM — Instituto de Geofísica (IGEF) | 32 | +0 | `exact` |
| `earth/USA` | Colorado School of Mines — Geology & Geological Engi | 30 | +0 | `exact` |
| `earth/MEX` | UABC — Instituto de Investigaciones Oceanológicas (I | 30 | +0 | `exact` |
| `earth/USA` | University of Washington (UW) — ESS, Atmospheric & C | 29 | +0 | `exact` |
| `sat/USA` | Rensselaer Polytechnic Institute (RPI) — MANE | 20 | +8 | `exact` |

## 4. Safety Guards & Honest Skips

- `RS_USA_OU_ARRC` (`https://arrc.ou.edu/committees.html`, 2 KB): **Skipped** (committees page, not researcher directory).
- `EARTH_CAN_DALHOUSIE_EES_OCEAN`: **Oceanography unit untouched** to avoid attaching the EES faculty URL to Oceanography researchers (2 pre-existing `dal.ca` root URLs intentionally kept in `preflight_check_dsl`).
- **10 HTTP 200 targets unmatched** to existing `@inst` headers (all French `rs`/`sat` labs currently grouped under university thesis-supervisor buckets such as `ISTerre`, `LOA`, `Télécom Paris`, `LOPS`, `IRAP`, `LPP`, `LIRA`, `LATMOS`, `LPC2E`, `Lab-STICC`). Ready to be ingested as clean standalone lab upgrades in a future wave.
- **38 failed probes** (strict verified TLS / HTTP 403 / timeout / stub; never bypassed):

| Target ID | Field/ISO | Error | Attempted URL |
|---|---|---|---|
| `RS_USA_UMICH_CLASP` | `rs/USA` | `HTTP 403` | https://clasp.engin.umich.edu/people/ |
| `RS_USA_OSU_BPCRC` | `rs/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://byrd.osu.edu/people |
| `RS_USA_NASA_LARC` | `rs/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://science.larc.nasa.gov/people/ |
| `RS_USA_MSU_CGCEO` | `rs/USA` | `stub_212b` | https://geo.msu.edu/directory/index.html |
| `RS_USA_CUNY_CREST` | `rs/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://crest.cuny.edu/our-people/ |
| `RS_CAN_USHERBROOKE_CARTEL` | `rs/CAN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://cartel.recherche.usherbrooke.ca/chercheurs-3/ |
| `EARTH_MEX_CICESE` | `earth/MEX` | `URLError: [Errno 11002] getaddrinfo failed` | https://www.cicese.edu.mx/investigacion/division_de_ciencias_de_la_tierra/1 |
| `EARTH_USA_FSU_EOAS` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.eoas.fsu.edu/people/academic-faculty/ |
| `EARTH_USA_PRINCETON_GEOSCI_AOS` | `earth/USA` | `HTTP 403` | https://geosciences.princeton.edu/people/faculty |
| `EARTH_USA_NOAA_AOML` | `earth/USA` | `stub_2040b` | https://www.aoml.noaa.gov/hrd-staff/ |
| `EARTH_USA_UCSD_SIO` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://scripps.ucsd.edu/directory |
| `EARTH_USA_UA_GEO` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://geo.ua.edu/contact-us/directory/ |
| `EARTH_USA_LBNL_EESA` | `earth/USA` | `HTTP 403` | https://energygeosciences.lbl.gov/people/division-personnel/ |
| `EARTH_USA_UCI_ESS` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.ess.uci.edu/directory_profiles/faculty |
| `SAT_MEX_CICESE` | `sat/MEX` | `URLError: [Errno 11002] getaddrinfo failed` | https://www.cicese.edu.mx/investigacion/optica/1 |
| `SAT_USA_RUTGERS_MAE` | `sat/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://mae.rutgers.edu/people/faculty |
| `SAT_CAN_UALBERTA_SPACE` | `sat/CAN` | `URLError: [WinError 10054] An existing connection was forcibly closed by the remote host` | https://www.ualberta.ca/en/physics/people/faculty.html |
| `SAT_CAN_UVIC_CFAR` | `sat/CAN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.uvic-cfar.com/team |
| `SAT_USA_CUA_IACS_PHASER` | `sat/USA` | `HTTP 403` | https://engineering.catholic.edu/explore-our-college/centers-institutes-research/institute-astrophysics-and-computational-sciences-iacs/personnel |
| `ASTRO_USA_UCLA_PA` | `astro/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.pa.ucla.edu/faculty.html |
| `ASTRO_USA_JHU_PA` | `astro/USA` | `HTTP 403` | https://physics-astronomy.jhu.edu/people/ |
| `ASTRO_USA_UCR_PA` | `astro/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.physics.ucr.edu/people/faculty |
| `ASTRO_USA_UMASS_ASTRO` | `astro/USA` | `HTTP 403` | https://www.umass.edu/astronomy/about/directory/faculty |
| `ASTRO_USA_GSU_PA` | `astro/USA` | `HTTP 403` | https://physics-astro.gsu.edu/directory/ |
| `ASTRO_USA_UCD_PA` | `astro/USA` | `HTTP 403` | https://physics.ucdavis.edu/people/faculty |
| `ASTRO_MEX_UNAM_ICN` | `astro/MEX` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://software.nucleares.unam.mx/directorio/personal |
| `ASTRO_CAN_MCMASTER_PHAS` | `astro/CAN` | `stub_2011b` | https://academiccalendars.romcmaster.ca/preview_entity.php?catoid=64&ent_oid=8564&returnto=14609&print |
| `ASTRO_USA_GATECH_CRA` | `astro/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://physics.gatech.edu/people/directory |
| `RS_FRA_CHAMPS_SUR_MARNE_LASTIG` | `rs/FRA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.umr-lastig.fr/members/ |
| `RS_GBR_CRANFIELD_RSG` | `rs/GBR` | `HTTP 502` | https://www.cranfield.ac.uk/centres/cranfield-environment-centre/research-groups/applied-remote-sensing-group |
| `SAT_FRA_LIMOGES_XLIM` | `sat/FRA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.xlim.fr/recherche/pole-electronique/systemes-rf/ |
| `SAT_FRA_RENNES_IETR` | `sat/FRA` | `URLError: timed out` | https://www.ietr.fr/membres-de-lequipe-scee |
| `RS_MEX_COLPOS_MONTECILLO` | `rs/MEX` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.colpos.mx/posgrados/edafologia/doctorado/integrantes-del-nucleo-academico |
| `RS_USA_NOAA_NESDIS_STAR` | `rs/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.star.nesdis.noaa.gov/star/star_orgchart_accessible.php |
| `EARTH_MEX_UABCS` | `earth/MEX` | `URLError: timed out` | https://www.uabcs.mx/dacmc/docentes |
| `EARTH_MEX_UAS_FACIMAR` | `earth/MEX` | `URLError: [Errno 11001] getaddrinfo failed` | http://facimar.maz.uasnet.mx/listado-de-docentes/ |
| `EARTH_USA_NIU_EAE` | `earth/USA` | `stub_2011b` | https://catalog.niu.edu/preview_entity.php?catoid=55&ent_oid=3911&returnto=2852&print |
| `EARTH_USA_RUTGERS_EPS_DMCS` | `earth/USA` | `URLError: timed out` | https://eps.rutgers.edu/people/faculty |

## 5. Verification

- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `55,583` records, `16,784` unique personal links, `unknown` held at `2,253`.
- `node tools/verify_atlas.cjs --check rs/CAN,rs/FRA,rs/GBR,rs/GRC,rs/MEX,rs/POL,rs/PRT,rs/USA,earth/CAN,earth/MEX,earth/USA,sat/CAN,sat/FRA,sat/MEX,sat/USA,astro/CAN,astro/USA`: **PASSED**.
