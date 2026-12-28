# Wave 4B — Low-Quota Toolkit & NA Directory/Profile Upgrade Notes

Added on **2026-12-28** using the new reusable low-quota Atlas pipeline (`tools/probe_batch.py` + `tools/verify_atlas.cjs`). Executed with **1 single `build.cjs` + `audit.cjs` run**, **0** Playwright runs, and **0** browser subagent runs (since `countries.geojson`, `template.html`, and `/vi/*.html` were untouched).

## Reusable Toolkit Created

1. [`tools/probe_batch.py`](../tools/probe_batch.py): Multi-threaded HTTP directory prober (default verified TLS; never disables cert verification or bypasses 403/CAPTCHA) + reusable DSL hygiene helpers (`clean_name`, `is_excluded_role`, `preflight_check_dsl`).
2. [`tools/verify_atlas.cjs`](../tools/verify_atlas.cjs): Fast (<2s) post-sync verifier validating `dist/` cleanup, `AUDIT-REPORT.md` hard errors = `0`, finite `city.point` across all `164` built field/country JSON files, SVG path presence, and per-target institution/people/profile/root-URL metrics.

## Before / After Metrics (`AUDIT-REPORT.md` — `NA` All 4 Fields)

| Field | Region | Unique people | `staff` | `profile` % (Before → After) | Root URL % (Before → After) |
|---|---|---:|---:|---:|---:|
| `astro` | `na` | 7,736 | 2,426 | 0.6% → **1.0%** (+0.4 pp) | 27.8% → **24.1%** (-3.7 pp) |
| `earth` | `na` | 7,832 | 3,878 | 0.1% → **0.1%** | 35.2% → **33.5%** (-1.7 pp) |
| `rs` | `na` | 3,773 | 1,623 | 0.7% → **1.2%** (+0.5 pp) | 56.9% → **56.1%** (-0.8 pp) |
| `sat` | `na` | 3,798 | 1,756 | 3.5% → **3.5%** | 28.7% → **28.7%** |

- Global build totals: **53,813** records (**15,540** personal links, **+49** net), `unknown` roles unchanged at **2,253**, **0** hard errors, **4** subset near-duplicates, **0** programme institution variants, **179** SVG country shapes, **164** field/country JSON files with `0` invalid coordinates.
- No new Vietnamese strings introduced (`i18n/en.json` unchanged at `20,610` entries).

## Upgraded NA Flagship Institutions (11 Live HTTP `200` Directories)

| Field | Country | Institution | Upgrade Summary | Verified Live Directory URL |
|---|---|---|---|---|
| `astro` | `USA` | MIT – Kavli Institute for Astrophysics and Space Research (MKI) | Replaced `8` bare root metadata URLs | `https://space.mit.edu/people/` |
| `astro` | `USA` | Cornell University – Department of Astronomy | Replaced bare root URLs + attached matched personal profile links (`astro.cornell.edu/<slug>`) | `https://astro.cornell.edu/faculty` |
| `astro` | `USA` | University of Pennsylvania – Department of Physics and Astronomy | Replaced bare root URLs + attached matched personal profile links (`physics.upenn.edu/people/...`; `29` combined Cornell+UPenn profile links matched) | `https://www.physics.upenn.edu/index.php/people/standing-faculty` |
| `astro` | `USA` | Texas A&M University — Mitchell Institute | Replaced `9` bare root URLs | `https://mitchell.tamu.edu/people/` |
| `earth` | `MEX` | UNAM — Instituto de Geofísica (IGEF) & SSN | Replaced bare root URLs across `72` records | `https://www.geofisica.unam.mx/directorio/` |
| `earth` | `MEX` | UNAM — Instituto de Geología (IGL) | Replaced bare root URLs across `69` records (`159` total replaced in `MEX/institutes.txt`) | `https://www.geologia.unam.mx/directorio` |
| `earth` | `USA` | Woods Hole Oceanographic Institution (WHOI) | Replaced `2` bare root metadata URLs | `https://www.whoi.edu/who-we-are/people/` |
| `rs` | `USA` | University of Wisconsin–Madison — SSEC / CIMSS | Replaced `22` bare root URLs + attached **`19`** verified `ssec.wisc.edu/staff/<slug>` personal profile links (did **not** bulk-import the untitled A–Z staff page to avoid leaking admin/IT staff) | `https://www.ssec.wisc.edu/staff/` |
| `rs` | `USA` | University of Colorado Boulder — CIRES, NSIDC & Earth Lab | Replaced `3` bare root URLs | `https://cires.colorado.edu/people` |
| `sat` | `CAN` | University of Toronto — UTIAS | Replaced `1` bare root metadata URL (retained lab homepages) | `https://www.utias.utoronto.ca/faculty-directory/` |
| `sat` | `USA` | MIT — Dept. of Aeronautics and Astronautics (AeroAstro) | Verified live directory URL (`people/` already set; retained lab homepages) | `https://aeroastro.mit.edu/people/` |

## Skipped / Unavailable Probed NA Targets (18 of 29, Logged Honestly)

- **Windows Python TLS CA verification failures (not bypassed):** `pa.ucla.edu`, `physics.ucr.edu`, `eoas.fsu.edu`, `scripps.ucsd.edu`, `mae.rutgers.edu`, `aero.umd.edu`.
- **HTTP `403` (not bypassed):** `physics-astronomy.jhu.edu`, `physics.ucdavis.edu`, `geosciences.princeton.edu`, `clasp.engin.umich.edu`, `byrd.osu.edu`.
- **HTTP `404`:** `astro.indiana.edu`, `arrc.ou.edu`, `csr.utexas.edu`, `aero.psu.edu`, `astro.cornell.edu/research-associates`.
- **DNS error:** `cicese.edu.mx`.
- **Stub / JS shell:** `aoml.noaa.gov/people/` (`2,040B`), `globalchange.msu.edu/people/` (`212B`).
