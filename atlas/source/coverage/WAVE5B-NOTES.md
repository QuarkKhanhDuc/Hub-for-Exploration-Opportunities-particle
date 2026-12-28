# Wave 5B Notes — Gemini Web Batch 2 (`earth/apac` + `astro/apac`)

Date: 2026-12-28
Source file: `c:\Users\HP\Downloads\gemini-code-1798457949114.json` (30 targets → 34 probe URLs).
Pipeline: `tools/probe_batch.py` (strict verified TLS) → deterministic HTML parse & preflight → `i18n/en.json` sync → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global Before / After Metrics

| Metric | Post-Wave 5A | Post-Wave 5B | Delta |
|---|---:|---:|---:|
| Total records | 54,814 | **55,583** | **+769** |
| Unique personal links | 16,105 | **16,533** | **+428** |
| `staff` (confirmed supervisors) | 20,247 | **20,734** | **+487** |
| `researcher` | 9,890 | **9,985** | **+95** |
| `postdoc` | 5,511 | **5,605** | **+94** |
| `student` | 10,747 | **10,840** | **+93** |
| `emeritus` / `guest` / `tech` | 1,213 / 2,306 / 2,647 | 1,213 / 2,306 / 2,647 | **0** |
| `unknown` | 2,253 | **2,253** | **0** *(fixed 4 `Viện sĩ` → `Giáo sư (Academician)`)* |
| Field/country JSON files | 174 | **177** | **+3** (`earth/SGP`, `earth/KOR`, `earth/CHN`) |
| `i18n/en.json` entries | 20,746 | **20,827** | **+81** |
| Hard audit errors | 0 | **0** | 0 |
| Subset near-dups / single-word names | 4 / 30 | 4 / 30 | 0 |

## 2. Priority Regions Jump (`earth/apac` & `astro/apac`)

| Field | Region | Countries (5A → 5B) | Insts (5A → 5B) | Unique People (5A → 5B) | `staff` (5A → 5B) | `profile` % | Root URL % |
|---|---|---:|---:|---:|---:|---:|---:|
| `earth` | `apac` | 6 → **9** (+3) | 9 → **20** (+11) | 451 → **847** (**+396, +87.8%**) | 256 → **585** (+329) | **74.3%** | **0.0%** |
| `astro` | `apac` | 7 → **7** | 14 → **21** (+7) | 1,025 → **1,393** (**+368, +35.9%**) | 261 → **416** (+155) | **63.0%** | **0.1%** |

## 3. Institutions Added (18 New Flagships, +769 Active People)

| Field/ISO | Institution | Active People | Source URL |
|---|---|---:|---|
| `earth/AUS` | UNSW Sydney — Climate Change Research Centre (CCRC) | **34** | `unsw.edu.au/research/ccrc/about-us/our-people` |
| `earth/SGP` | NTU — Asian School of the Environment (ASE) | **37** | `ntu.edu.sg/ase/aboutus/staff-directory/faculty` |
| `earth/IND` | IIT Bombay — Dept. of Earth Sciences | **29** | `geos.iitb.ac.in/people/current-faculty` |
| `earth/IND` | IIT Roorkee — Dept. of Earth Sciences | **25** | `iitr.ac.in/Departments/Earth%20Sciences%20Department/People/Faculty/index.html` |
| `earth/IND` | IIT Kanpur — Dept. of Earth Sciences | **17** | `iitk.ac.in/es/index.php/faculty` |
| `earth/JPN` | Tohoku Univ. — Depts. of Geophysics & Earth Science | **100** *(deduped `Yo Fukushima`)* | `gp.tohoku.ac.jp/research/organization-en.html` + `es.tohoku.ac.jp/EN/?page_id=30` |
| `earth/JPN` | Nagoya Univ. — ISEE | **81** | `isee.nagoya-u.ac.jp/en/message/members.html` |
| `earth/KOR` | SNU — School of Earth and Environmental Sciences (SEES) | **35** | `sees.snu.ac.kr/en/research-faculty/faculty/fulltime` |
| `earth/KOR` | Yonsei Univ. — Dept. of Earth System Sciences | **11** | `bk21eaa.yonsei.ac.kr/en/index.php?hCode=MEMBERS_02_02` |
| `earth/TWN` | NTU — NTU Ocean Center | **19** | `occ.ntu.edu.tw/eng/pages/member.html` |
| `earth/CHN` | USTC — School of Earth and Space Sciences (page 1, `partial`) | **10** | `fusep.ustc.edu.cn/category/earth-and-space-sciences/` |
| `astro/AUS` | Swinburne Univ. — CAS | **108** | `swinburne.edu.au/.../centre-for-astrophysics-supercomputing/our-people/` |
| `astro/JPN` | Kyoto Univ. — Dept. of Astronomy | **11** | `www2.kusastro.kyoto-u.ac.jp/en/staff` |
| `astro/JPN` | NAOJ — Division of Science | **69** | `sci.nao.ac.jp/main/en/member-en` |
| `astro/KOR` | Yonsei Univ. — Dept. of Astronomy | **10** | `bk21eaa.yonsei.ac.kr/en/index.php?hCode=MEMBERS_02_02&department=3` |
| `astro/IND` | Indian Institute of Astrophysics (IIA Bengaluru) | **99** | `iiap.res.in/people/academic/` |
| `astro/IND` | Raman Research Institute (RRI) — A&A Group | **10** | `rri.res.in/research/astronomy-and-astrophysics` |
| `astro/CHN` | Nanjing Univ. — School of Astronomy and Space Science | **64** | `astronomylab.nju.edu.cn/English/Faculty/index.html` |

## 4. Honest Log of HTTP 200 Targets Skipped After Inspection

- `EARTH_CHN_TSINGHUA_DESS`: client-side JS template (`{:ename}`, no static roster rows).
- `ASTRO_TWN_NTHU_IOA`: JS-rendered tabs without inline faculty roster in static HTML.
- `EARTH_TWN_NCU_ATM`: mailto-only table cells without cleanly structured role/name pairs.
- `ASTRO_IND_RRI_AA_B`: general institute faculty page (superseded by Astronomy & Astrophysics-specific `ASTRO_IND_RRI_AA_A`).

## 5. Honest Log of Failed Probes (11 Total)

| Target ID | Field/ISO | Error | Attempted URL |
|---|---|---|---|
| `EARTH_AUS_MONASH_EAE` | `earth/AUS` | `HTTP 403` | https://www.monash.edu/science/schools/earth-atmosphere-environment/our-people/academic |
| `EARTH_AUS_UNIMELB_SGEAS` | `earth/AUS` | `HTTP 403` | https://sgeas.unimelb.edu.au/about/people/academic-staff |
| `EARTH_NZL_VUW_SGEES` | `earth/NZL` | `HTTP 403` | https://www.wgtn.ac.nz/sgees/about/staff |
| `EARTH_NZL_OTAGO_GEOL` | `earth/NZL` | `HTTP 403` | https://www.otago.ac.nz/geology/staff |
| `EARTH_SGP_NUS_TMSI` | `earth/SGP` | `stub_212b` | https://www.tmsi.nus.edu.sg/people/research-staff/ |
| `EARTH_JPN_KYOTO_EPS_A` | `earth/JPN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.eps.sci.kyoto-u.ac.jp/division/staff/index-e.html |
| `EARTH_JPN_KYOTO_EPS_B` | `earth/JPN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.dpri.kyoto-u.ac.jp/member_en/ |
| `EARTH_CHN_PKU_SESS` | `earth/CHN` | `stub_76b` | https://sess2.pku.edu.cn/english/people/index.htm |
| `ASTRO_AUS_UNIMELB_ASTRO` | `astro/AUS` | `HTTP 403` | https://physics.unimelb.edu.au/research/research-groups-and-centres/research-groups/astrophysics/people |
| `ASTRO_NZL_CANTERBURY_ASTRO_A` | `astro/NZL` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.canterbury.ac.nz/research/about-uc-research/research-groups-and-centres/gravity-and-cosmology-group |
| `ASTRO_NZL_CANTERBURY_ASTRO_B` | `astro/NZL` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.canterbury.ac.nz/research/about-uc-research/research-groups-and-centres/astroparticle-physics-group |

## 6. Verification

- `preflight_check_dsl()` across all 12 touched files: **0 errors** after removing 1 cross-unit duplicate (`Yo Fukushima` in Tohoku Earth Science).
- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `unknown` held at `2,253` (after mapping 4 `Viện sĩ (Academician)` rows to `Giáo sư (Academician)`), `0` new `registry_bucket`s, `0` new single-word names, `0` new subset near-dups.
- `node tools/verify_atlas.cjs --check earth/AUS,earth/SGP,earth/IND,earth/JPN,earth/KOR,earth/TWN,earth/CHN,astro/AUS,astro/JPN,astro/KOR,astro/IND,astro/CHN`: **PASSED**.
