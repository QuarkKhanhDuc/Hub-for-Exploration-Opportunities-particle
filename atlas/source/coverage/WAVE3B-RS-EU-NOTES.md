# Wave 3B — Priority 2: `rs/eu` Expansion Notes

Added on **2026-12-28** following the European statistical estimation roadmap (`rs/eu` had the largest *within-institution* undercount due to `149` registry buckets). **Zero** new `registry_bucket` / thesis-supervisor entries were created; every added or upgraded record was deterministically parsed from live HTTP `200` official institutional staff directories, with strict exclusion of emeritus, retired, honorary, alumni, pure engineering/technical, and administrative staff.

## Added & Upgraded Institutions (7 Flagship Centres across `FRA`, `GBR`, `DEU`, `ESP`)

| Country | Action | Institution | Records (Before → After) | Source |
|---|---|---|---:|---|
| `FRA` | **NEW** | LETG — Littoral, Environnement, Télédétection, Géomatique (UMR 6554 CNRS, Nantes/Brest/Rennes/Caen) | 0 → **139** | `letg.cnrs.fr/gouvernance/membres/` (52 faculty/researchers, 51 PhD, 36 contract; excl. emeritus, engineers/techs, associates) |
| `FRA` | **UPGRADE** | UMR Espace-Dev (IRD, Univ. Montpellier & overseas) | 31 → **115** | `espace-dev.fr/annuaire/` (full Prof/DR/MCF/CR/postdoc/PhD roster w/ personal links; excl. emeritus, admin, comms, STAPS, pure engineers/techs) |
| `GBR` | **NEW** | SENSE — Centre for Satellite Data in Environmental Science (CDT, Edinburgh & Leeds) | 0 → **195** | `eo-cdt.org/students/` (70 PhD students + 125 supervisors w/ external `noc.ac.uk`, `bas.ac.uk`, `ed.ac.uk`, `dur.ac.uk`, `leeds.ac.uk` profile links) |
| `GBR` | **UPGRADE** | University of Southampton — Southampton Geospatial | 7 → **37** | `southampton.ac.uk/.../southampton-geospatial/our-people?page=1..4` (all 37 w/ personal profile links) |
| `DEU` | **UPGRADE** | TU Dresden — Institut für Photogrammetrie und Fernerkundung (IPF) | 2 → **9** | `tu-dresden.de/.../photogrammetrie/die-professur/beschaeftigte` (excl. secretariat) |
| `DEU` | **UPGRADE** | TU Braunschweig — Institut für Geodäsie und Photogrammetrie (IGP) | 1 → **10** | `tu-braunschweig.de/igp/mitarbeiter` (excl. secretariat & technical staff) |
| `ESP` | **NEW** | Universidad de Valladolid — Grupo de Óptica Atmosférica (GOA-UVa) | 0 → **13** | `goa.uva.es/staff/` (excl. alumni `"now at..."`, external collaborators, computer engineer, lab techs) |

## Skipped / Unavailable Official Sources (Logged Honestly)

- `GBR`: `pml.ac.uk` (`403`), `le.ac.uk` (`403`), `research-information.bris.ac.uk` (`403`), `ed.ac.uk/geosciences/about/our-people` (TLS certificate error), `cpom.org.uk` / `comet.nerc.ac.uk` / `nceo.ac.uk/people/` / `nottingham.ac.uk/ngi/people` / `aber.ac.uk` (`404`).
- `FRA`: `umr-lastig.fr` (TLS certificate error), `umr-tetis.cirad.fr` (timeout), `sertit.unistra.fr` (`500`), `en.dynafor.fr/permanents` (primarily landscape ecology without remote-sensing subgroup tagging — skipped to preserve `rs` domain purity).
- `DEU`: `geographie.hu-berlin.de` & `geographie.fau.de` (anti-bot challenge page — skipped without bypassing), `ipf.kit.edu/team.php` (`404`).
- `ITA`: `eurac.edu` (`429 Too Many Requests`), `irea.cnr.it` & `tlc.unipv.it` (timeout).
- `ESP`: `ipl.uv.es` / `uv.es/ucg` (`404`/timeout), `creaf.cat/en/people` (`404`).
- `CHE` / `BEL`: `geo.uzh.ch` (timeout), `remotesensing.vito.be` / `uclouvain.be/.../elie/people` (`404`).
