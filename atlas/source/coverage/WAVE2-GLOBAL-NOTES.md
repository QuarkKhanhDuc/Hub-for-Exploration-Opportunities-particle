# Wave 2 (Part 2) — Global 6-Region Launch Notes (`APAC`, `LATAM`, `MENA-AF`)

Added on **2026-12-28** to light up all 6 global Atlas region tabs (`eu`, `na`, `apac`, `latam`, `mena_af`, `world`). Every researcher record was deterministically parsed from live-fetched HTTP `200` official institutional pages with **0%** bare root URLs and strict exclusion of emeritus, retired, honorary, visiting, and administrative/support staff.

## Included Datasets (416 records across 9 country-field datasets)

| Region | Field | Country | Institution(s) | Records | Source |
|---|---|---|---|---:|---|
| `apac` | `astro` | `TWN` | ASIAA — Academia Sinica (Taipei) | 64 | `asiaa.sinica.edu.tw/people/fellow.php` + `/postdoc.php` |
| `apac` | `astro` | `IND` | IUCAA (Pune) + NCRA-TIFR (Pune) | 117 | `iucaa.in/en/people*`, `ncra.tifr.res.in/people?filter=Academic` |
| `apac` | `earth` | `NZL` | University of Auckland — School of Environment | 15 | `profiles.auckland.ac.nz/search?by=text&type=user&v=&d=Environment` (page 1; excl. unranked/admin/honorary) |
| `latam` | `astro` | `CHL` | PUC Chile — Instituto de Astrofísica (Santiago) | 67 | `www3.astro.puc.cl/DUDA/` (`academicos`, `postdoc`, `doctorado`) |
| `latam` | `astro` | `BRA` | USP — IAG, Departamento de Astronomia (São Paulo) | 37 | `iag.usp.br/institucional/equipe/corpo-docente/astronomia` (CNPq Lattes links) |
| `latam` | `earth` | `BRA` | USP — IAG (`Geofísica` + `Ciências Atmosféricas`) | 36 | `iag.usp.br/institucional/equipe/corpo-docente/{geofisica,ciencias-atmosfericas}` |
| `mena_af` | `astro` | `ZAF` | South African Astronomical Observatory (NRF-SAAO) | 29 | `saao.ac.za/astronomers/research_staff/` |
| `mena_af` | `astro` | `ISR` | Tel Aviv University — Department of Astrophysics | 19 | `en-exact-sciences.tau.ac.il/astrophysics/faculty_members` |
| `mena_af` | `earth` | `ISR` | Tel Aviv University — Porter School (Env & Earth Sci) | 32 | `en-exact-sciences.tau.ac.il/geosciences/faculty_members` |

## Skipped / Unavailable Official Sources (Logged Honestly)

- `SGP` — absent from 110m `countries.geojson`; replaced with `NZL` in `apac`.
- `wgtn.ac.nz/sgees/about/staff`, `otago.ac.nz/geology/people` — Cloudflare HTTP `403`.
- `canterbury.ac.nz/science/schools-and-departments/school-of-earth-and-environment` — HTTP `404`.
- `earthsciences.waikato.ac.nz/people` — network error (`TypeError`).
- `science.uct.ac.za`, `weizmann.ac.il` — connect timeout (`UND_ERR_CONNECT_TIMEOUT`).
- `idia.ac.za/people/`, `wits.ac.za/physics/about-us/staff/`, `phys.huji.ac.il/people/faculty` — HTTP `404`.
