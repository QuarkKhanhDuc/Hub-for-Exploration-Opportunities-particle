# Wave 7A Notes — `astro` Coverage Push Toward >80%

Date: 2026-12-28
Pipeline: 38 targets probed (`tools/probe_batch.py`, strict verified TLS) + 6 sub-pages (SYSU, Yale PD/Grad, UCSC) → deterministic parse & lossless merge → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global & `astro` Before / After Metrics

| Metric | Post-Wave 6A | Post-Wave 7A | Delta |
|---|---:|---:|---:|
| Total records | 55,583 | **55,730** | **+147** |
| Unique personal links | 16,926 | **17,073** | **+147** |
| `staff` / `researcher` / `postdoc` / `student` | 20,734 / 9,985 / 5,605 / 10,840 | **20,762 / 10,009 / 5,642 / 10,898** | **+28 / +24 / +37 / +58** |
| `unknown` / `emeritus` / `guest` / `tech` | 2,253 / 1,213 / 2,306 / 2,647 | unchanged | **0** |
| Hard audit errors | 0 | **0** | **0** |
| Subset near-dups | 4 | 6 *(review: `Aris Lalakos` CITA, `Evan Davis` UCSC)* | +2 |
| Single-word names | 30 | **30** | **0** |

## 2. `astro` Coverage vs 80% Benchmark

| Region | Pre-Wave 7A | Post-Wave 7A | R&D Benchmark | Coverage % |
|---|---:|---:|---:|---:|
| `astro/eu` | 13,057 | **13,057** | 15,000 | **87.0%** *(90.8% raw rows)* |
| `astro/na` | 7,736 | **7,858** (+122) | 11,500 | **68.3%** |
| `astro/apac` | 1,393 | **1,397** (+4) | 7,500 | **18.6%** |
| **Combined `EU+NA+APAC`** | **22,186** | **22,312** (+126) | **34,000** | **65.6%** *(needs ~+4,888 unique to cross 80%)* |

## 3. Institutions Added / Expanded (+147 Active People)

| Action | ISO | Institution | Active Delta | Source |
|---|---|---|---:|---|
| **NEW** | `CHN` | USTC — Dept. of Astronomy (page 1, `partial`) | **+4** | `https://fusep.ustc.edu.cn/category/astronomy/` |
| EXPAND | `CAN` | CITA (University of Toronto) | 26 → **86** (**+60**) | `https://www.cita.utoronto.ca/people/` |
| EXPAND | `USA` | UC Santa Cruz — Dept. of Astronomy & Astrophysics | 57 → **95** (**+38**, -4 root URLs) | `https://astronomy.ucsc.edu/people/` |
| EXPAND | `USA` | Univ. of Washington — Dept. of Astronomy | 85 → **104** (**+19**, -1 root URL) | `https://astro.washington.edu/people` |
| EXPAND | `USA` | Yale Univ. — Dept. of Astronomy (YCAA) | 69 → **86** (**+17**) | `astronomy.yale.edu/people/{faculty,research-scientists,graduate-students}` |
| EXPAND | `CAN` | Dunlap Institute for Astronomy & Astrophysics | 34 → **42** (**+8**) | `https://www.dunlap.utoronto.ca/about/people/` |
| EXPAND | `USA` | Cornell Univ. — Dept. of Astronomy | 82 → **83** (**+1**) | `https://astro.cornell.edu/faculty` |

## 4. Honest Log of Failed Probes (23 Total)

| Target ID | ISO | Error | Attempted URL |
|---|---|---|---|
| `ASTRO_IND_ARIES` | `IND` | `HTTP 404` | https://www.aries.res.in/people/scientists |
| `ASTRO_IND_IISC_JAP` | `IND` | `HTTP 404` | https://physics.iisc.ac.in/~jap/faculty.php |
| `ASTRO_IND_HRI` | `IND` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.hri.res.in/research/astrophysics/ |
| `ASTRO_TWN_NCU_IA` | `TWN` | `HTTP 404` | https://www.astro.ncu.edu.tw/en/people/faculty |
| `ASTRO_TWN_NTNU_CAG` | `TWN` | `HTTP 404` | https://www.cag.ntnu.edu.tw/en/faculty-2/ |
| `ASTRO_TWN_NTU_GIA` | `TWN` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.phys.ntu.edu.tw/enphysics/faculty.html |
| `ASTRO_CHN_BNU_DOA` | `CHN` | `URLError: [Errno 11001] getaddrinfo failed` | https://astro.bnu.edu.cn/en/people/faculty/index.htm |
| `ASTRO_AUS_UQ_ASTRO` | `AUS` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://smp.uq.edu.au/research/astrophysics |
| `ASTRO_AUS_USQ_ASTRO` | `AUS` | `HTTP 404` | https://www.unisq.edu.au/research/institutes-centres/iaess/centre-for-astrophysics/our-people |
| `ASTRO_AUS_WSU_ASTRO` | `AUS` | `HTTP 404` | https://www.westernsydney.edu.au/schools/sose/our_people |
| `ASTRO_JPN_OSAKA` | `JPN` | `URLError: [Errno 11001] getaddrinfo failed` | https://www-astro.ess.sci.osaka-u.ac.jp/en/member/ |
| `ASTRO_JPN_TSUKUBA` | `JPN` | `HTTP 404` | https://www2.ccs.tsukuba.ac.jp/Astro/members.html |
| `ASTRO_JPN_HIROSHIMA` | `JPN` | `HTTP 404` | https://www-heas.hepl.hiroshima-u.ac.jp/en/members/ |
| `ASTRO_JPN_RIKEN_ABBL` | `JPN` | `URLError: [Errno 11001] getaddrinfo failed` | https://abbl.riken.jp/en/members/ |
| `ASTRO_KOR_KHU` | `KOR` | `HTTP 404` | https://khuastro.khu.ac.kr/en/people/faculty |
| `ASTRO_KOR_SEJONG` | `KOR` | `URLError: [Errno 11001] getaddrinfo failed` | http://astro.sejong.ac.kr/en/people/faculty |
| `ASTRO_NZL_AUCKLAND` | `NZL` | `HTTP 404` | https://www.auckland.ac.nz/en/science/about-the-faculty/department-of-physics/research/astrophysics.html |
| `ASTRO_USA_STSCI` | `USA` | `HTTP 404` | https://www.stsci.edu/stsci-research/research-directory |
| `ASTRO_USA_COLUMBIA` | `USA` | `HTTP 403` | https://www.astro.columbia.edu/content/people |
| `ASTRO_USA_UCLA` | `USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1006)` | https://www.astro.ucla.edu/people/ |
| `ASTRO_USA_PSU` | `USA` | `HTTP 404` | https://science.psu.edu/astro/people |
| `ASTRO_CAN_WATERLOO` | `CAN` | `HTTP 404` | https://uwaterloo.ca/astrophysics-centre/people-profiles |
| `ASTRO_CAN_VICTORIA` | `CAN` | `URLError: [Errno 11001] getaddrinfo failed` | https://www.uvic.ca/science/physics/people/faculty/index.php |

## 5. Verification

- `TOTAL HARD PREFLIGHT ERRORS: 0` across all 5 touched `countries/` files.
- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `unknown` held at `2,253`, `0` new single-word names.
- `node tools/verify_atlas.cjs --check astro/CHN,astro/USA,astro/CAN`: **PASSED**.
