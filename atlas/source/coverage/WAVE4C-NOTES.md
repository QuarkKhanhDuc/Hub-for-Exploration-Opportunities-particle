# Wave 4C Notes — Low-Quota Expansion (`APAC`, `EU`, `NA`; all 4 fields)

Executed on **2026-12-28** using the lean pipeline (`probe_batch.py` + single `build.cjs`/`audit.cjs` + `verify_atlas.cjs`). No `countries.geojson` or `template.html` edits; Playwright suite and browser subagent were intentionally skipped per Wave 4B efficiency protocol.

## Global Before / After Metrics

| Metric | Post-Wave 4B | Post-Wave 4C | Delta |
|---|---:|---:|---:|
| Total records | 53,813 | **54,047** | **+234** |
| Personal profile links | 15,540 | **15,695** | **+155** |
| `staff` | 19,649 | **19,791** | **+142** |
| `researcher` | 9,783 | **9,800** | **+17** |
| `postdoc` | 5,445 | **5,475** | **+30** |
| `student` | 10,517 | **10,562** | **+45** |
| `emeritus` / `guest` / `tech` | 1,213 / 2,306 / 2,647 | 1,213 / 2,306 / 2,647 | 0 / 0 / 0 |
| `unknown` roles | 2,253 | **2,253** | **0** |
| `i18n/en.json` entries | 20,610 | **20,629** | **+19** |
| Audit hard errors | 0 | **0** | **0** |
| Subset near-dups | 4 | **4** | **0** |
| Single-word names | 28 | **30** | +2 (`Navrose`, `Abhishek` — real IITK faculty mononyms) |
| Programme inst variants | 0 | **0** | 0 |
| New `registry_bucket` entries | 0 | **0** | 0 |

## Priority Region Deltas (`AUDIT-REPORT.md`)

| Field | Region | Countries | Insts | Empty | Buckets | Total | Unique | Staff | Students | Profile % | Root URL % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `astro` | `eu` | 44 | 397 | 3 | 0 | 13057 | 13035 | 3527 | 2008 | 38.1% | 5.1% |
| `astro` | `na` | 3 | 401 | 0 | 0 | 7736 | 7730 | 2426 | 1544 | 1.0% | 24.1% |
| `astro` | `apac` | 7 | 13 | 0 | 0 | 939 | 939 | 244 | 59 | 66.5% | 0.1% |
| `earth` | `eu` | 24 | 92 | 0 | 0 | 6557 | 6555 | 2097 | 2269 | 58.4% | 0.0% |
| `earth` | `na` | 3 | 358 | 0 | 0 | 7873 | 7871 | 3914 | 1494 | 0.8% | 33.2% |
| `earth` | `apac` | 6 | 9 | 0 | 0 | 451 | 451 | 256 | 78 | 88.0% | 0.0% |
| `rs` | `eu` | 32 | 331 | 0 | 149 | 4404 | 4397 | 2135 | 443 | 72.7% | 3.8% |
| `rs` | `na` | 3 | 263 | 0 | 0 | 3773 | 3773 | 1623 | 960 | 1.2% | 56.1% |
| `rs` | `apac` | 2 | 2 | 0 | 0 | 44 | 44 | 29 | 0 | 0.0% | 0.0% |
| `sat` | `eu` | 28 | 169 | 0 | 38 | 3871 | 3871 | 1228 | 355 | 43.9% | 3.5% |
| `sat` | `na` | 3 | 228 | 0 | 0 | 3798 | 3798 | 1756 | 510 | 3.5% | 28.7% |
| `sat` | `apac` | 3 | 5 | 0 | 0 | 129 | 129 | 129 | 0 | 72.1% | 0.0% |

Key regional gains vs. post-Wave 4B baseline:
- `astro/apac`: `11 → 13` insts, `820 → 939` unique (`+119`, `+14.5%`), `staff` `211 → 244` (`+33`), `root` `0.1%`.
- `sat/apac`: `3 → 5` insts, `56 → 129` unique (`+73`, `+130.4%`), `staff` `56 → 129` (`+73`), `prof` `46.4% → 72.1%`, `root` `0.0%`.
- `earth/na`: `358` insts, `7,832 → 7,871` unique (`+39` net after dedup), `staff` `3,878 → 3,914` (`+36`), `prof` `0.1% → 0.8%`, `root` `33.5% → 33.2%`.

## Added & Upgraded Institutions

| Field / ISO | Institution | Action | Active `p:` | Unique Personal URLs | Source Directory | Hygiene Notes |
|---|---|---|---:|---:|---|---|
| `astro/AUS` | University of Sydney — Sydney Institute for Astronomy (SIfA) | New (added) | 79 | 16 (20.3%) | https://sifa.sydney.edu.au/people/ | 16 acad (excl. 2 Emeritus) + 18 postdocs + 45 PhDs; excl. Astralis/engineering staff |
| `astro/JPN` | Tohoku University — Astronomical Institute | New (added) | 41 | 19 (46.3%) | https://www.astr.tohoku.ac.jp/en/member/ | 29 faculty/FRIS/project faculty + 12 postdocs from official `membersEnData.js` |
| `sat/IND` | IIT Kanpur — Department of Aerospace Engineering | New (added) | 33 | 33 (100.0%) | https://www.iitk.ac.in/aero/faculty | 33 unique active faculty (deduped 17 tab repeats; `G.M.Kamath` → `G. M. Kamath`; includes faculty mononyms `Navrose`, `Abhishek`) |
| `sat/IND` | IIT Madras — Department of Aerospace Engineering | New (added) | 40 | 34 (85.0%) | https://ae.iitm.ac.in/faculty/ | 40 active faculty (excl. 1 Visiting Professor); 6 root `href="/"` replaced with directory URL |
| `earth/CAN` | University of British Columbia (UBC) | Upgraded (lossless) | 92 | 53 (57.6%) | https://www.eoas.ubc.ca/people/faculty | 11 old EOAS faculty → 53 live faculty (excl. Emeritus/Adjunct/Honorary); kept 32 non-faculty researchers/RAs/postdocs + 1 emeritus + IOF unit (upgraded `oceans.ubc.ca` → `/people/`, removed dup `Evgeny Pakhomov`) |

## HTTP 200 Pages Skipped (Non-Parseable / Anti-Bot / Anti-Downgrade)

| ID | Field/ISO | URL | Reason |
|---|---|---|---|
| `ASTRO_AUS_UNSW` | `astro/AUS` | https://www.unsw.edu.au/science/our-schools/physics/about-us/our-people | Index/navigation hub (0 role keywords in HTML) |
| `ASTRO_CHN_NJU` | `astro/CHN` | https://astronomy.nju.edu.cn/en/People/Faculty/index.html | Redirected/rendered Chinese news homepage (0 faculty cards) |
| `ASTRO_IND_TIFR` | `astro/IND` | https://www.tifr.res.in/~daa/people.html | 2.5 KB directory index page (links only, no inline roster) |
| `EARTH_GBR_OXF` | `earth/GBR` | https://www.earth.ox.ac.uk/people/ | JS-filtered directory (0 `/people/<slug>` links in static HTML) |
| `SAT_GBR_SURREY` | `sat/GBR` | https://www.surrey.ac.uk/surrey-space-centre/people | Subpages (`academic-staff`, `research-staff`) yielded only 12 people vs. 29 already in Atlas — skipped to prevent downgrade |
| `EARTH_CAN_UTOR` | `earth/CAN` | https://www.es.utoronto.ca/people/faculty | JS anti-bot challenge (`Verifying you are human.`) — never bypassed |

## Failed / Unreachable Probe Targets (30 / 41 — Never Bypassed)

| ID | Field/ISO | Error | URL |
|---|---|---|---|
| `ASTRO_AUS_MON` | `astro/AUS` | `HTTP 403` | https://www.monash.edu/science/schools/physics/about/staff |
| `ASTRO_JPN_KYOTO` | `astro/JPN` | `HTTP 404` | https://www.kusastro.kyoto-u.ac.jp/en/member/ |
| `ASTRO_JPN_NAOJ` | `astro/JPN` | `HTTP 404` | https://www.nao.ac.jp/en/about-naoj/organization/researchers.html |
| `ASTRO_KOR_YONSEI` | `astro/KOR` | `URLError: timed out` | https://astro.yonsei.ac.kr/astro_en/people/faculty.do |
| `ASTRO_CHN_USTC` | `astro/CHN` | `HTTP 410` | https://astro.ustc.edu.cn/en/people/ |
| `ASTRO_CHN_SJTU` | `astro/CHN` | `URLError: timed out` | https://astro.sjtu.edu.cn/en/people/faculty |
| `ASTRO_IND_IIA` | `astro/IND` | `HTTP 403` | https://www.iiap.res.in/people/faculty/ |
| `EARTH_AUS_MON` | `earth/AUS` | `HTTP 403` | https://www.monash.edu/science/schools/earth-atmosphere-environment/about/staff |
| `EARTH_AUS_MELB` | `earth/AUS` | `HTTP 403` | https://sgeas.unimelb.edu.au/about/our-people |
| `EARTH_JPN_KYOTO` | `earth/JPN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.kugi.kyoto-u.ac.jp/en/member/ |
| `EARTH_JPN_TOHOKU` | `earth/JPN` | `HTTP 404` | https://www.gp.tohoku.ac.jp/en/member/ |
| `EARTH_TWN_NTU` | `earth/TWN` | `URLError: [SSL: WRONG_VERSION_NUMBER] wrong version number (_ssl.c:1006)` | https://geosciences.ntu.edu.tw/en/people/faculty |
| `EARTH_NZL_VUW` | `earth/NZL` | `HTTP 403` | https://www.wgtn.ac.nz/sgees/about/staff |
| `EARTH_IND_IITK` | `earth/IND` | `URLError: timed out` | https://www.iitk.ac.in/es/faculty |
| `EARTH_IND_IITB` | `earth/IND` | `HTTP 404` | https://www.geos.iitb.ac.in/index.php/en/people/faculty |
| `RS_JPN_CSIS` | `rs/JPN` | `HTTP 404` | https://www.csis.u-tokyo.ac.jp/english/members/ |
| `RS_TWN_NCKU` | `rs/TWN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: certificate has expired (_ssl.c:1006)` | https://www.geomatics.ncku.edu.tw/en/faculty/ |
| `RS_IND_IIRS` | `rs/IND` | `HTTP 403` | https://www.iirs.gov.in/faculty |
| `RS_SGP_NUS` | `rs/SGP` | `stub_212b` | https://fass.nus.edu.sg/geog/people/ |
| `RS_NZL_OTAGO` | `rs/NZL` | `HTTP 403` | https://www.otago.ac.nz/surveying/staff |
| `RS_AUS_RMIT` | `rs/AUS` | `HTTP 404` | https://www.rmit.edu.au/about/schools-colleges/science/our-disciplines/geospatial-science |
| `SAT_IND_IISC` | `sat/IND` | `HTTP 404` | https://aero.iisc.ac.in/people/faculty/ |
| `SAT_AUS_UNSW_CBR` | `sat/AUS` | `HTTP 404` | https://www.unsw.edu.au/canberra/our-research/research-centres-and-institutes/unsw-canberra-space/our-people |
| `SAT_AUS_SYD_AMME` | `sat/AUS` | `HTTP 404` | https://www.sydney.edu.au/engineering/schools/school-of-aerospace-mechanical-and-mechatronic-engineering/our-people.html |
| `SAT_JPN_KYUSHU` | `sat/JPN` | `HTTP 403` | https://www.aero.kyushu-u.ac.jp/en/staff/ |
| `SAT_JPN_TOHOKU` | `sat/JPN` | `URLError: [Errno 11001] getaddrinfo failed` | https://www.aero.mech.tohoku.ac.jp/en/staff/ |
| `EARTH_GBR_CAM` | `earth/GBR` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.esc.cam.ac.uk/directory |
| `SAT_NLD_TUD` | `sat/NLD` | `HTTP 404` | https://www.tudelft.nl/en/ae/organisation/departments/space-engineering/people |
| `SAT_SWE_KTH` | `sat/SWE` | `HTTP 404` | https://www.kth.se/en/eecs/about-us/organisation/divisions/spp/people |
| `RS_CAN_UW` | `rs/CAN` | `HTTP 404` | https://uwaterloo.ca/geography-environmental-management/people-profiles |

## Verification

- `probe_batch.preflight_check_dsl()`: **0 errors** across all 4 touched DSL files (`countries/AUS`, `countries/JPN`, `fields/sat/countries/IND`, `fields/earth/countries/CAN`).
- `node build.cjs` + `node tools/audit.cjs`: **0 errors**, `179` country/territory shapes, `2.06 MB` `index.html`, `unknown` roles unchanged (`2,253`).
- Synced `dist/index.html` and `dist/data/*` into `F:/spaceweb/mainweb/atlas/` and deleted `source/dist/`.
- `node tools/verify_atlas.cjs --check astro/AUS,astro/JPN,sat/IND,earth/CAN`: **PASSED** (`164` field/country JSON files verified, `0` invalid city coords, `0` hard errors).
  - Note: `verify_atlas.cjs` counts any non-root `pe.url` (including directory fallback URLs) in its `prof %` column, whereas the table above reports strictly unique personal profile URLs excluding directory fallbacks.
