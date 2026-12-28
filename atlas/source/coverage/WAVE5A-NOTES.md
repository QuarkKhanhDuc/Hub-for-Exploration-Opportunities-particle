# Wave 5A Notes — Gemini Web Batch 1 (`rs/apac` + `sat/apac`)

Date: 2026-12-28
Pipeline: Gemini Web JSON discovery (Batch 1, 30 targets → 36 probe URLs + 4 pagination sub-URLs) → `tools/probe_batch.py` (strict verified TLS) → deterministic HTML parse & preflight → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global Before / After Metrics

| Metric | Post-Wave 4D | Post-Wave 5A | Delta |
|---|---:|---:|---:|
| Total records | 54,309 | **54,814** | **+505** |
| Unique personal links | 15,917 | **16,105** | **+188** |
| `staff` (confirmed supervisors) | 19,866 | **20,247** | **+381** |
| `researcher` | 9,814 | **9,890** | **+76** |
| `postdoc` | 5,488 | **5,511** | **+23** |
| `student` | 10,722 | **10,747** | **+25** |
| `emeritus` / `guest` / `tech` | 1,213 / 2,306 / 2,647 | 1,213 / 2,306 / 2,647 | **0** |
| `unknown` | 2,253 | **2,253** | **0** |
| Field/country JSON files | 164 | **174** | **+10** |
| `i18n/en.json` entries | 20,671 | **20,746** | **+75** |
| Hard audit errors | 0 | **0** | 0 |
| Subset near-dups / single-word names | 4 / 30 | 4 / 30 | 0 |

## 2. Priority Regions Jump (`rs/apac` & `sat/apac`)

| Field | Region | Countries (4D → 5A) | Insts (4D → 5A) | Unique People (4D → 5A) | `staff` (4D → 5A) | `profile` % | Root URL % |
|---|---|---:|---:|---:|---:|---:|---:|
| `rs` | `apac` | 2 → **9** (+7) | 2 → **14** (+12) | 44 → **324** (**+280, +636%**) | 29 → **188** (+159) | 0.0% → **30.2%** | **0.0%** |
| `sat` | `apac` | 3 → **6** (+3) | 5 → **10** (+5) | 129 → **354** (**+225, +174%**) | 129 → **351** (+222) | **51.7%** | **0.0%** |

## 3. Institutions Added (17 New Flagships, +505 Active People)

| Field/ISO | Institution | Active People | Source URL |
|---|---|---:|---|
| `rs/AUS` | UNSW Sydney — Surveying and Geospatial Engineering (SAGE) | **26** (6 acad + 20 HDR) | `unsw.edu.au/engineering/sage/our-people` |
| `rs/NZL` | University of Canterbury — Geospatial Research Institute Toi Hangarau | **66** | `geospatial.ac.nz/people/` |
| `rs/SGP` | NTU — Asian School of the Environment (ASE) | **37** | `ntu.edu.sg/ase/aboutus/staff-directory/faculty` |
| `rs/IND` | IIT Roorkee — Geospatial Engineering Group (GEG) | **4** | `civil.iitr.ac.in/GEG/Faculty.aspx` |
| `rs/VNM` | HUMG — Faculty of Geomatics and Land Administration | **23** (13 RS/Photo + 10 Geodesy) | `gla.humg.edu.vn/gioi-thieu/co-cau-to-chuc/...` |
| `rs/JPN` | Chiba University — CEReS | **37** (22 faculty/staff + 15 fellows) | `ceres.chiba-u.jp/en/what-ceres/staff/` |
| `rs/JPN` | The University of Tokyo — CSIS | **18** | `csis.u-tokyo.ac.jp/member/` |
| `rs/KOR` | University of Seoul — Dept. of Geoinformatics | **8** | `uos.ac.kr/eng/web/contents/UOS_Academics_01_06_08` |
| `rs/KOR` | Inha University — Dept. of Geoinformatic Engineering | **7** | `eng.inha.ac.kr/eng/3590/subview.do?...` |
| `rs/TWN` | NCU — Center for Space and Remote Sensing Research (CSRSR) | **14** | `www1.csrsr.ncu.edu.tw/about/faculty.php` |
| `rs/TWN` | NCKU — Dept. of Geomatics | **8** | `geomatics.ncku.edu.tw/p/412-1225-31812.php?Lang=en` |
| `rs/CHN` | Peking University — IRSGIS | **32** | `irsgis.pku.edu.cn/english/facultystaff/index.htm` |
| `sat/AUS` | UNSW Canberra — UNSW Canberra Space | **8** | `unsw.edu.au/canberra/.../unsw-canberra-space/our-people` |
| `sat/KOR` | KAIST — Dept. of Aerospace Engineering | **53** | `ae.kaist.ac.kr/boards/lists/board_faculty_en` |
| `sat/IND` | IISc Bengaluru — Dept. of Aerospace Engineering | **34** | `aero.iisc.ac.in/peoplehome/` |
| `sat/IND` | IIST — Aerospace Engineering & Avionics | **48** (25 Aero + 23 Avionics) | `iist.ac.in/department/{aerospace-engineering,avionics}/faculty` (+ `?page=1`) |
| `sat/CHN` | Beihang University — School of Astronautics | **82** | `is.buaa.edu.cn/en/info/1578/3351.htm` |

## 4. Honest Log of HTTP 200 Targets Skipped After Inspection

- `RS_CHN_WHU_RSIE_A` (Wuhan RSIE): overview page only had 3 full scholar names (no roles); `/persons/` sub-pages returned `anti_bot_challenge` (not bypassed).
- `RS_CHN_AIRCAS_A` / `RS_CHN_AIRCAS_B`: no inline person roster found in static HTML.
- `SAT_TWN_NCU_DSSE` / `SAT_TWN_NCKU_DAA`: navigation menus only (rosters loaded via JS/subpages).
- `SAT_SGP_NUS_STAR`: empty static content block (no inline team roster).
- `SAT_AUS_USYD_AMME`: mixed support/IT/lab officers without cleanly separated academic faculty labels.

## 5. Honest Log of Failed Probes (12 Total)

| Target ID | Field/ISO | Error | Attempted URL |
|---|---|---|---|
| `RS_AUS_UNIMELB_CSDILA` | `rs/AUS` | `HTTP 403` | https://eng.unimelb.edu.au/csdila/people/researchers |
| `RS_NZL_OTAGO_SURVEYING` | `rs/NZL` | `HTTP 403` | https://www.otago.ac.nz/surveying/staff |
| `RS_SGP_NUS_CRISP` | `rs/SGP` | `stub_212b` | https://crisp.nus.edu.sg/crisp_staff.html |
| `RS_SGP_NTU_EOS_RS` | `rs/SGP` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://earthobservatory.sg/research/centres-labs/eos-rs |
| `RS_IND_IIRS_ISRO_A` | `rs/IND` | `HTTP 403` | https://www.iirs.gov.in/Whos-who |
| `RS_IND_IIRS_ISRO_B` | `rs/IND` | `HTTP 403` | https://www.iirs.gov.in/profile-of-scientist-and-scientific-staff-of-geoinformatics-department |
| `RS_CHN_WHU_RSIE_B` | `rs/CHN` | `TimeoutError: The read operation timed out` | https://scholars.whu.edu.cn/en/organisations/school-of-geodesy-and-geomatics/ |
| `SAT_JPN_UTOKYO_AERO` | `sat/JPN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.aerospace.t.u-tokyo.ac.jp/en/faculty/ |
| `SAT_JPN_KYUTECH_SPACE` | `sat/JPN` | `URLError: timed out` | https://hyokadb02.jimu.kyutech.ac.jp/search?m=affiliation&l=en&a2=2001000&a3=4000281&s=1&o=affiliation |
| `SAT_IND_IITKGP_AERO` | `sat/IND` | `URLError: [Errno 11002] getaddrinfo failed` | http://www.ae.iitkgp.ac.in/aeroweb/navlinks/faculty.php |
| `RS_CHN_WHU_RSIE_PERSONS` | `rs/CHN` | `anti_bot_challenge` | https://scholars.whu.edu.cn/en/organisations/school-of-remote-sensing-and-information-engineering/persons/ |
| `RS_CHN_WHU_RSIE_PERSONS_P2` | `rs/CHN` | `anti_bot_challenge` | https://scholars.whu.edu.cn/en/organisations/school-of-remote-sensing-and-information-engineering/persons/?page=1 |

## 6. Verification

- `preflight_check_dsl()` across all 13 touched files: **0 errors**.
- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `unknown` held at `2,253`, `0` new `registry_bucket`s.
- `node tools/verify_atlas.cjs --check rs/AUS,rs/NZL,rs/SGP,rs/IND,rs/VNM,rs/JPN,rs/KOR,rs/TWN,rs/CHN,sat/AUS,sat/KOR,sat/IND,sat/CHN`: **PASSED** (`0.0%` root URLs across all 13 checked pairs).
