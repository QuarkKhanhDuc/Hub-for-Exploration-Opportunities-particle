# Wave 4D Notes — APAC Flagship Expansion & NA Bare-Root-URL / Profile Upgrade

Date: 2026-12-28
Pipeline: Low-quota batch probe (`tools/probe_batch.py`, strict verified TLS) → deterministic parse & lossless merge → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global Before / After Metrics

| Metric | Post-Wave 4C | Post-Wave 4D | Delta |
|---|---:|---:|---:|
| Total records | 54,047 | **54,309** | **+262** |
| Unique personal links | 15,695 | **15,917** | **+222** |
| `staff` (confirmed supervisors) | 19,791 | **19,866** | **+75** |
| `researcher` | 9,800 | **9,814** | **+14** |
| `postdoc` | 5,475 | **5,488** | **+13** |
| `student` | 10,562 | **10,722** | **+160** |
| `emeritus` | 1,213 | 1,213 | 0 |
| `guest` | 2,306 | 2,306 | 0 |
| `tech` | 2,647 | 2,647 | 0 |
| `unknown` | 2,253 | 2,253 | **0** |
| `i18n/en.json` entries | 20,629 | **20,671** | **+42** |
| Hard audit errors | 0 | **0** | 0 |
| Subset near-duplicates | 4 | 4 | 0 |
| Single-word names | 30 | 30 | 0 |
| Programme inst variants | 0 | 0 | 0 |

## 2. Priority Regions Before / After (`AUDIT-REPORT.md`)

| Field | Region | Insts | Unique (4C → 4D) | `staff` (4C → 4D) | `profile` % (4C → 4D) | Root URL % (4C → 4D) |
|---|---|---:|---:|---:|---:|---:|
| `astro` | `apac` | 13 → **14** | 939 → **1,025** (+86) | 244 → **261** (+17) | 66.5% → 63.1% | 0.1% → 0.1% |
| `earth` | `na` | 358 | 7,871 → **8,015** (+144) | 3,914 → **3,958** (+44) | 0.8% → **2.7%** | 33.2% → **32.3%** |
| `rs` | `na` | 263 | 3,773 → **3,807** (+34) | 1,623 → **1,637** (+14) | 1.2% → **2.2%** | 56.1% → **55.0%** |
| `astro` | `eu` / `na` | 397 / 401 | 13,057 / 7,736 | 3,527 / 2,426 | 38.1% / 1.0% | 5.1% / 24.1% |
| `earth` | `eu` / `apac` | 92 / 9 | 6,557 / 451 | 2,097 / 256 | 58.4% / 88.0% | 0.0% / 0.0% |
| `rs` | `eu` / `apac` | 331 / 2 | 4,404 / 44 | 2,135 / 29 | 72.7% / 0.0% | 3.8% / 0.0% |
| `sat` | `eu` / `na` / `apac` | 169 / 228 / 5 | 3,871 / 3,798 / 129 | 1,228 / 1,756 / 129 | 43.9% / 3.5% / 72.1% | 3.5% / 28.7% / 0.0% |

Note: `astro/JPN` reached **3 institutions / 187 active people / 100.0% personal/unit URLs / 0.0% root URLs**.

## 3. Institutions Added / Upgraded (8 Total)

| Action | Field/ISO | Institution | Active People Delta | URLs Upgraded / Root Removed | Source URL(s) |
|---|---|---|---:|---:|---|
| **NEW** | `astro/JPN` | The University of Tokyo — Department of Astronomy (DoA + IoA/RESCEU) | 0 → **86** (DoA=47, IoA/RESCEU=39) | 0 root URLs (excluded emeritus, undergrads, NAOJ/ISAS/Kavli IPMU cross-affiliates) | `astron.s.u-tokyo.ac.jp/en/members/{doa,graduate,students}/` |
| UPGRADE | `earth/USA` | Harvard University — Department of Earth and Planetary Sciences (EPS) | 66 → **115** (+49; split `Chiara Chung-Halpern` duplicate cleaned) | 64 URLs upgraded, 1 root removed | `https://eps.harvard.edu/people` |
| UPGRADE | `earth/USA` | The University of Texas at Austin — Jackson School of Geosciences | 133 → **168** (+35 EPS active faculty/research faculty/lecturers) | 15 URLs upgraded, 20 roots removed | `https://www.jsg.utexas.edu/people/` |
| UPGRADE | `earth/USA` | Georgia Institute of Technology — School of Earth and Atmospheric Sciences | 85 → **143** (+58 active faculty/postdocs/grads) | 1 root removed | `https://eas.gatech.edu/people` |
| UPGRADE | `earth/USA` | UCLA — EPSS & Atmospheric and Oceanic Sciences (AOS) | 175 → **175** (lossless) | 20 personal URLs upgraded, 1 root removed | `https://epss.ucla.edu/people/faculty/` |
| UPGRADE | `earth/USA` | Oregon State University (OSU) — CEOAS | 88 → **88** (lossless) | 13 personal URLs upgraded, 1 root removed | `https://ceoas.oregonstate.edu/directory` |
| UPGRADE | `rs/USA` | Penn State — Geography & Meteorology and Atmospheric Science | 34 → **68** (+34 RS/GIS/Spatial/Atmosphere/Hydrology members) | 22 personal URLs upgraded, 25 roots removed | `https://www.geog.psu.edu/directory` |
| UPGRADE | `earth/CAN` | Western University — Department of Earth Sciences | 41 → **41** (lossless) | 11 personal URLs upgraded, 15 roots removed | `https://www.uwo.ca/earth/people/faculty/index.html` |

## 4. Verification Summary

- `preflight_check_dsl()` (`countries.geojson`): **0 errors** across 5/6 files; 3 pre-existing cross-unit duplicate names in `OSU CEOAS` (`Ed Brook`, `Emily Eidam`, `Erin Pettit`, untouched rows).
- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `unknown` held at `2,253`, `0` new `registry_bucket`s, `0` new single-word names, `0` new subset near-duplicates.
- `node tools/verify_atlas.cjs --check astro/JPN,earth/USA,earth/CAN,rs/USA`: **PASSED** (`2.06 MB` `index.html`, `179` SVG shapes, `164` field/country JSON files, `0` invalid city coords).

## 5. Honest Log of HTTP 200 Targets Skipped After Inspection

- `RS_IND_IITR_CIVIL` (`https://civil.iitr.ac.in/faculty`, 294 KB): **Skipped** — 0 occurrences of Geomatics / Remote Sensing / GIS / Photogrammetry / Geodesy in extracted faculty table; cannot separate RS researchers from general Civil Engineering.
- `EARTH_CAN_DAL` (`https://www.dal.ca/faculty/science/earth-environmental-sciences/faculty-staff/faculty.html`): **Skipped** — all 30 bare root `https://www.dal.ca` rows belong to *Department of Oceanography* (whose faculty sub-page returned `HTTP 404`), not EES. Skipped to prevent inaccurate departmental URL citations.
- `EARTH_USA_RICE`, `RS_USA_UMD`, `RS_USA_CSU`, `EARTH_CAN_CARLETON`: **Skipped** — HTTP `200` landing/navigation hub pages without inline researcher listings.
- `ASTRO_JPN_UTOKYO` (`https://www.astron.s.u-tokyo.ac.jp/en/members/`): **Hub page** — replaced directly by its 3 verified sub-pages (`doa/`, `graduate/`, `students/`).

## 6. Honest Log of Failed Probes (25 Total)

| Target ID | Field/ISO | Error | Attempted URL |
|---|---|---|---|
| `RS_AUS_EORC` | `rs/AUS` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://eorc.space/people |
| `RS_AUS_JRSRP` | `rs/AUS` | `HTTP 404` | https://www.jrsrp.org.au/staff |
| `RS_AUS_UWA_CWSS` | `rs/AUS` | `HTTP 404` | https://www.uwa.edu.au/schools/centres/centre-for-water-and-spatial-science/our-team |
| `RS_AUS_CDU` | `rs/AUS` | `HTTP 404` | https://www.cdu.edu.au/research/environmental-livelihoods-nahc/remote-sensing-earth-observation |
| `RS_TWN_NCU_CSRSR` | `rs/TWN` | `HTTP 404` | https://www1.csrsr.ncu.edu.tw/en/member.php |
| `RS_JPN_KYOTO_GEO` | `rs/JPN` | `URLError: [Errno 11001] getaddrinfo failed` | https://www.geoinf.kuciv.kyoto-u.ac.jp/en/members/ |
| `RS_JPN_CHIBA_CERES` | `rs/JPN` | `HTTP 404` | https://www.cr.chiba-u.jp/en/member/ |
| `RS_IND_IITKGP_CORAL` | `rs/IND` | `URLError: [Errno 11002] getaddrinfo failed` | http://www.coral.iitkgp.ac.in/people.php |
| `EARTH_AUS_UWA` | `earth/AUS` | `HTTP 404` | https://www.uwa.edu.au/schools/earth-sciences/our-people |
| `EARTH_AUS_MQ` | `earth/AUS` | `HTTP 403` | https://www.mq.edu.au/faculty-of-science-and-engineering/departments-and-schools/school-of-natural-sciences/our-people |
| `EARTH_NZL_OTAGO` | `earth/NZL` | `HTTP 403` | https://www.otago.ac.nz/geology/people |
| `EARTH_NZL_UC` | `earth/NZL` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.canterbury.ac.nz/study/academic-study/science/science-schools-and-departments/school-of-earth-and-environment/people |
| `EARTH_IND_IITKGP_GG` | `earth/IND` | `URLError: [Errno 11002] getaddrinfo failed` | https://www.iitkgp.ac.in/department/GG |
| `EARTH_IND_IITR_ES` | `earth/IND` | `HTTP 404` | https://es.iitr.ac.in/faculty |
| `EARTH_JPN_NAGOYA_EPS` | `earth/JPN` | `HTTP 404` | https://www.eps.nagoya-u.ac.jp/en/members/ |
| `EARTH_JPN_HOKKAIDO_EP` | `earth/JPN` | `HTTP 404` | https://www.ep.sci.hokudai.ac.jp/en/members/ |
| `SAT_IND_IITKGP_AE` | `sat/IND` | `URLError: [Errno 11002] getaddrinfo failed` | https://www.iitkgp.ac.in/department/AE |
| `SAT_IND_IISC_AE` | `sat/IND` | `HTTP 403` | https://aero.iisc.ac.in/people/faculty/ |
| `SAT_KOR_KAIST_AE` | `sat/KOR` | `HTTP 404` | https://ae.kaist.ac.kr/en/people/faculty/ |
| `SAT_KOR_SNU_AE` | `sat/KOR` | `HTTP 404` | https://aerospace.snu.ac.kr/en/people/faculty |
| `SAT_JPN_KYOTO_AE` | `sat/JPN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.kuaero.kyoto-u.ac.jp/en/members/ |
| `SAT_JPN_NAGOYA_AE` | `sat/JPN` | `HTTP 404` | https://www.nuae.nagoya-u.ac.jp/en/member/ |
| `ASTRO_JPN_NAGOYA` | `astro/JPN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.a.phys.nagoya-u.ac.jp/en/members/ |
| `EARTH_USA_WISC` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://geoscience.wisc.edu/people/faculty/ |
| `EARTH_CAN_DAL_OCN` | `earth/CAN` | `HTTP 404` | https://www.dal.ca/faculty/science/oceanography/faculty-staff/faculty.html |

## 7. Next High-Leverage Priorities (Wave 4E)

1. **`rs/apac` (still 2 countries / 2 insts / 44 people)** and **`earth/apac` (6 countries / 9 insts / 451 people)**: use verified official directory URLs from web search directly rather than guessing subpaths, focusing on reachable hosts (`chiba-u`, `ncku`, `ncu`, `kyoto-u`, `snu`, `kaist`, `rmit`, `csiro`, `ga.gov.au`).
2. **`rs/na` (`55.0%` root URLs)** and **`earth/na` (`32.3%` root URLs)**: continue high-hit-rate (~92% HTTP 200) lossless bare-root-URL & personal-profile upgrades on flagship US/Canadian directories (`UMD`, `UW`, `CU Boulder`, `PSU`, `Caltech`, `Toronto`, `Waterloo`, `Calgary`, `McMaster`).
3. **`rs/eu` (`149` legacy buckets)** and **`sat/eu` (`38` legacy buckets)**: opportunistically replace highest-count buckets with verified live department directories.
