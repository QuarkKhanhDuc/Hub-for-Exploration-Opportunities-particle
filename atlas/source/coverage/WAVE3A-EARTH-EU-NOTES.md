# Wave 3A — Priority 1: `earth/eu` Expansion Notes

Added on **2026-12-28** following the statistical estimation roadmap (`earth/eu` was the largest European gap at `4,910` researchers / `~30–38%` estimated coverage). Every researcher record was deterministically parsed from live-fetched HTTP `200` official institutional staff directories, with **0.0%** bare root URLs and strict exclusion of emeritus, retired, honorary, visiting/guest, and administrative/technical staff.

## Track 3A-1 — Depth Expansion in 6 Major Under-Covered European Countries

| Country | Institution Added | Records | Scope & Source |
|---|---|---:|---|
| `DEU` | GFZ Helmholtz Centre for Geosciences (Potsdam) | 540 | 21 scientific sections `/en/section/<slug>/staff`; excludes guests, cross-section duplicates, and labeled admin/secretariat; `Dr.` conservatively classified as `researcher` |
| `DEU` | Max-Planck-Institut für Meteorologie (MPI-M, Hamburg) | 264 | `mpimet.mpg.de/en/institute/staff` (index omits titles; conservatively classified as `researcher`) |
| `CHE` | ETH Zürich — Institute for Atmospheric and Climate Science (IAC) | 152 | `iac.ethz.ch/people-iac.html` (excludes emeritus, visitors, external PhDs, BSc/MSc, PostDiploma, admin, IT, technical staff) |
| `ITA` | Sapienza Università di Roma — Dipartimento di Scienze della Terra (DST) | 126 | `/it/elenco-docenti` (60), `/it/collaboratori-ricerca` (44), `/it/personale-igag-cnr` (22) |
| `ITA` | Università di Bologna — Dipartimento di Scienze Biologiche, Geologiche e Ambientali (BiGeA) | 204 | Faculty (90), Research fellows (20), PhD students (94) with `unibo.it/sitoweb/` links (interdisciplinary scope noted transparently) |
| `ESP` | Institut de Ciències del Mar (ICM-CSIC, Barcelona) | 118 | Marine Geosciences (55) & Physical and Technological Oceanography (63) from `icm.csic.es/en/staff?page=0..22` (excludes General/Research Services, Fisheries, Biology) |
| `AUT` | Universität Wien — Institut für Meteorologie und Geophysik (IMG) | 43 | 6 research group staff pages (excludes `i.R.`, visitors, Old Friends) |
| `AUT` | Universität Innsbruck — Department of Atmospheric and Cryospheric Sciences (ACINN) | 44 | `uibk.ac.at/en/acinn/people/` (excludes retired, former members, admin advisors, engineers) |
| `BEL` | Ghent University (UGent) — Department of Geology (MinPet) | 14 | `ugent.be/we/geologie/en/research/minpet/staff-members` (excludes lab technicians & thin-section lab) |

## Track 3A-2 — Breadth Expansion in 4 Newly Added Eastern/Southern European Countries

| Country | Institution(s) Added | Records | Scope & Source |
|---|---|---:|---|
| `HRV` | University of Zagreb PMF — Dept. of Geophysics (43) & Dept. of Geology (30) | 73 | `pmf.unizg.hr/geof/djelatnici`, `pmf.unizg.hr/geol/odsjek_-_o_nama/djelatnici` (excludes emeritus, library, sample prep, admin, external list) |
| `SVN` | University of Ljubljana NTF — Dept. of Geology | 24 | `ntf.uni-lj.si/og/en/employees/` (`KMPM`, `KAG`, `KSPRG`; excludes untitled `zzz` admin/tech rows) |
| `ROU` | Babeș-Bolyai University Cluj-Napoca — Dept. of Geology | 26 | `biogeo.ubbcluj.ro/pages/geologie/?page_id=136964` (excludes emeritus, pure `Laborant`, untitled affiliates) |
| `TUR` | Istanbul Technical University (ITU) — Eurasia Institute of Earth Sciences (AYBE) | 40 | `eies.itu.edu.tr/en/staff/academic-staff` (3 departments: Ecology & Evolution 8, Climate & Marine 20, Solid Earth 12; excludes emeritus) |

## Skipped / Unavailable Official Sources (Logged Honestly)

- `CHE` (`unige.ch/sciences/terre/en/people/`): returned security verification challenge; skipped without bypassing.
- `EST` (`geoloogia.ut.ee`, `taltech.ee`): returned HTTP `403 Forbidden`.
- `SVK` (`geo.sav.sk`), `SRB` (`rgf.bg.ac.rs`), `BGR` (`niggg.bas.bg`, `geology.bas.bg`, `gea.uni-sofia.bg`), `BEL` (`sciences.uliege.be`), `FRA` (`lgltpe.ens-lyon.fr`), `ITA` (`dst.uniroma1.it`): TLS certificate verification failures; skipped without bypassing TLS.
- `FRA` (`ipgp.fr`, `geologie.ens.fr`, `lmd.ipsl.fr`, `geosciences.univ-rennes.fr`, `lmd.ens.fr`): request timeouts; `get.omp.eu` iframe returned HTTP `401 Unauthorized`; `latmos.ipsl.fr/fr/annuaire/` rendered dynamically without static staff entries.
- `ROU` (`infp.ro/index.php?i=staff`): returned live earthquake catalog instead of a staff roster.
- `ITA` (`distad.unimi.it/en/department/contacts/people`): JS-rendered without static profile entries.
- `AUT` (`erdwissenschaften.uni-graz.at`): DNS lookup failure on `geowissenschaften.uni-graz.at`.
- `BEL` (`ugent.be/we/geologie/en/people`): redirected to Microsoft Azure SSO login; skipped cleanly.
