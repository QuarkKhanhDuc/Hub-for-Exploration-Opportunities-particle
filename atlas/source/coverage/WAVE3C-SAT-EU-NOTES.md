# Wave 3C — Priority 3: `sat/eu` Expansion Notes

Added on **2026-12-28** following the European statistical estimation roadmap (`sat/eu` started at `3,154` unique researchers / `~37–52%` estimated coverage). **Zero** new `registry_bucket` entries were created; every upgraded record was deterministically parsed from live HTTP `200` official institutional staff directories with personal profile URLs (`profile` % jumped `30.5% → 43.9%`, `Root URL` % dropped `4.8% → 3.5%`).

## Upgraded Flagship Institutions (`ITA`, `GBR`)

| Country | Action | Institution | Records (Before → After) | Source |
|---|---|---|---:|---|
| `ITA` | **UPGRADE** | Politecnico di Torino — DIMEAS (Mechanical & Aerospace Engineering) | 16 → **452** | `dimeas.polito.it/en/personale/elenco` (157 faculty, 45 research contractors/assistants, 250 PhD candidates w/ `polito.it` profile links; excl. emeritus, former, guests, external collaborators, pure adjuncts, admin/tech). Interdisciplinary scope noted transparently. |
| `ITA` | **UPGRADE** | Università di Bologna — DIN (Industrial & Aerospace Engineering, Bologna & Forlì) | 9 → **286** | `ingegneriaindustriale.unibo.it/en/department/organisation-and-people/` (120 faculty, 19 research fellows, 147 PhD students w/ `unibo.it/sitoweb/` links; excl. adjunct/visiting, admin/tech). Interdisciplinary scope noted transparently. |
| `GBR` | **UPGRADE** | University of Southampton — Astronautics Research Group | 12 → **17** | `southampton.ac.uk/research/groups/astronautics-group?page=0..3` (100% `southampton.ac.uk/people/` profile links; excl. emeritus/visiting). |

## Verified Existing Counts Retained (No Downgrade)

- `GBR`: `surrey.ac.uk/surrey-space-centre/people/*` returned **27** unique current links (retained richer existing **30**); `strath.ac.uk` ACE page listed **9** core faculty (retained existing **22**).
- `DEU`: `unibw.de/space-en/members` listed **15** founding/core faculty (retained richer existing **19**).

## Skipped / Unavailable Official Sources (Logged Honestly)

- `GBR`: `ucl.ac.uk/mssl/people` (`403 Forbidden`), `cranfield.ac.uk` (`502 Bad Gateway`).
- `DEU`: `asg.ed.tum.de` (TLS certificate verification failure), `zarm.uni-bremen.de`, `tu.berlin/raumfahrttechnik`, `irs.uni-stuttgart.de`, `sla.rwth-aachen.de` (`404`).
- `ITA`: `cisas.unipd.it` (timeout), `dima.uniroma1.it` (DNS/`404`).
- `FRA`: `ias.universite-paris-saclay.fr` (timeout), `csug.fr`, `csum.umontpellier.fr`, `isae-supaero.fr`, `onera.fr` (`404`).
- `BEL`: `aeronomie.be` (no public centralized staff directory), `vki.ac.be`, `csl.uliege.be` (`404`).
- `NLD`: `tudelft.nl/en/ae/organisation/departments/space-engineering` subpages (`404`).
