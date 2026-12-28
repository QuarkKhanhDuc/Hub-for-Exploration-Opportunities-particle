# Wave 2 (Part 1) — APAC Launch Notes (`VNM`, `JPN`, `AUS`, `KOR`)

Added on **2026-12-28**. Every researcher record was deterministically parsed from live-fetched HTTP `200` official institutional pages or structured JSON APIs, with **0%** bare root URLs and strict exclusion of emeritus, retired, honorary, visiting (except where explicitly labeled as affiliated external coordinators), and administrative/support staff.

## Included Datasets (449 records across 9 country-field datasets)

| Field | Country | Institution(s) | Records | Source |
|---|---|---|---:|---|
| `astro` | `VNM` | USTH Space & Earth Sciences (5) + IFIRSE/ICISE SAGI (2 external coordinators) | 7 | `usth.edu.vn/en/staff/staff-department-of-space-and-earth-sciences/`, `ifirse.icise.vn/sagi-group.html` |
| `sat` | `VNM` | USTH Department of Space and Earth Sciences | 18 | `usth.edu.vn/en/staff/staff-department-of-space-and-earth-sciences/` (pages 1–2, excl. Academic Assistant) |
| `rs` | `VNM` | USTH Department of Space and Earth Sciences | 18 | `usth.edu.vn/en/staff/staff-department-of-space-and-earth-sciences/` (pages 1–2) |
| `earth` | `VNM` | VNU-HUS Faculty of Geology (22) + IGP-VAST 6 divisions (30) + USTH Earth & Climate (13) | 65 | `geology.hus.vnu.edu.vn/about/danh-sach-can-bo/`, `igp-vast.vn/index.php/vi/to-chuc/...`, `usth.edu.vn/...` |
| `astro` | `JPN` | Kavli IPMU — University of Tokyo (Kashiwa) | 60 | `db.ipmu.jp/member/s/member_web.json` (filtered to Cosmology/Astrophysics/Astronomy/Astroparticle/High Energy Astrophysics; excl. `Visiting*` & expired) |
| `earth` | `JPN` | Earthquake Research Institute (ERI) — University of Tokyo | 61 | `eri.u-tokyo.ac.jp/en/member/` (excl. Technical Supporting Section) |
| `astro` | `AUS` | ANU — Research School of Astronomy and Astrophysics (RSAA) | 139 | `rsaa.anu.edu.au/people/academics` + `/people/students` |
| `earth` | `AUS` | ANU — Research School of Earth Sciences (RSES) | 70 | `earthsciences.anu.edu.au/people/faculty` + `/people/academics` |
| `astro` | `KOR` | Seoul National University (SNU) — Astronomy Program | 11 | `astron.snu.ac.kr/%ea%b5%90%ec%88%98/` (tenure-track faculty) |

## Skipped / Unavailable Official Sources (Logged Honestly)

- `vnsc.org.vn` — TLS error (`UNABLE_TO_VERIFY_LEAF_SIGNATURE`); skipped without bypassing TLS validation.
- `physics.hcmiu.edu.vn` — TLS error (`UNABLE_TO_VERIFY_LEAF_SIGNATURE`); skipped without bypassing TLS validation.
- `remosat.usth.edu.vn` — TLS error (`CERT_HAS_EXPIRED`); skipped.
- `space.usth.edu.vn` / `sse.hcmiu.edu.vn` — DNS error (`ENOTFOUND`).
- `hcmiu.edu.vn/en/` — returned 177-byte stub.
- `hmo.hus.vnu.edu.vn` — `/can-bo-giang-vien` and `/gioi-thieu/doi-ngu-can-bo` returned HTTP `404`.
- `ifirse.icise.vn/astrophysics-cosmology-group.html` — returned 13-byte empty body.
- `igp-vast.vn` HTTPS — `ECONNREFUSED`; plain HTTP worked for 6 division pages, though several lists are incomplete or truncated by email-obfuscation `<script>` blocks.
- `astro.snu.ac.kr` — connect timeout (replaced by live `astron.snu.ac.kr`).
