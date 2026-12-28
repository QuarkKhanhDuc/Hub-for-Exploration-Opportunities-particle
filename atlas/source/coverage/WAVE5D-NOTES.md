# Wave 5D Notes — Bulk Lossless Upgrade of 82 NA & EU Targets

Date: 2026-12-28
Inputs: 3 Gemini Web JSON batches (`gemini-code-1798458836387.json`, `1798459092355.json`, `1798458846617.json` → 82 unique `mode: "upgrade"` targets).
Pipeline: `tools/probe_batch.py` (16 workers, strict verified TLS) → lossless upgrade (`apply_wave5d_upgrades.py`) → single `build.cjs` + `tools/audit.cjs` → `dist/` sync → `tools/verify_atlas.cjs`.

## 1. Global Before / After Metrics

| Metric | Post-Wave 5C | Post-Wave 5D | Delta |
|---|---:|---:|---:|
| Total records | 55,583 | **55,583** | **0 (100% lossless)** |
| Unique personal links | 16,784 | **16,855** | **+71** |
| Bare root URLs replaced in DSL | — | **423** | **-423** |
| Institutions upgraded | — | **33** (`9` earth, `21` rs, `3` sat) | **+33** |
| `unknown` / `emeritus` / `guest` / `tech` | 2,253 / 1,213 / 2,306 / 2,647 | unchanged | **0** |
| Hard audit errors | 0 | **0** | 0 |

## 2. Priority Regions Root URL % & Profile % Improvement

| Field | Region | Unique People | `profile` % (5C → 5D) | Root URL % (5C → 5D) | Delta Root % |
|---|---|---:|---:|---:|---:|
| `rs` | `na` | 3,807 | 4.9% → **5.5%** (+0.6 pp) | 43.6% → **40.7%** | **-2.9 pp** |
| `earth` | `na` | 8,015 | 3.8% → **4.5%** (+0.7 pp) | 26.7% → **24.3%** | **-2.4 pp** |

*(Cumulative NA Root URL % drop since Wave 4C: `rs/na` **56.1% → 40.7%** [-15.4 pp], `earth/na` **33.2% → 24.3%** [-8.9 pp].)*

## 3. Top 20 Upgraded Institutions (of 33 Total)

| Field/ISO | Institution | Root URLs Fixed | Profiles Added | Match |
|---|---|---:|---:|---|
| `earth/USA` | Indiana University Bloomington — Department of Earth | 24 | +20 | `exact` |
| `earth/USA` | Woods Hole Oceanographic Institution (WHOI) | 41 | +0 | `exact` |
| `earth/USA` | University of Connecticut (UConn) — Earth Sciences & | 26 | +13 | `exact` |
| `rs/USA` | University of Colorado Boulder — CIRES, NSIDC & Eart | 32 | +0 | `exact` |
| `earth/USA` | University of Kentucky — Department of Earth and Env | 19 | +13 | `exact` |
| `rs/USA` | University of Florida — School of Forest, Fisheries, | 21 | +7 | `exact` |
| `earth/USA` | Pacific Northwest National Laboratory (PNNL) — Atmos | 23 | +3 | `exact` |
| `rs/USA` | University of Houston — National Center for Airborne | 19 | +6 | `exact` |
| `rs/USA` | University of Iowa — IIHR—Hydroscience & Engineering | 20 | +4 | `exact` |
| `earth/MEX` | IPN — CICIMAR (Departamento de Oceanología) | 24 | +0 | `exact` |
| `rs/USA` | University of Missouri (Mizzou) — CGI, Geography, CA | 20 | +3 | `exact` |
| `rs/CAN` | University of Saskatchewan — ISAS (OSIRIS), GIWS & C | 22 | +0 | `exact` |
| `earth/CAN` | University of Calgary | 22 | +0 | `substr` |
| `earth/USA` | George Mason University — J. Shukla Department of At | 20 | +0 | `exact` |
| `earth/USA` | Stanford University — Doerr School of Sustainability | 19 | +0 | `exact` |
| `rs/USA` | NASA Goddard Institute for Space Studies (GISS) — Co | 6 | +1 | `exact` |
| `rs/FRA` | Université Clermont Auvergne — người hướng dẫn luận  | 4 | +1 | `substr` |
| `rs/FRA` | Institut Agro — người hướng dẫn luận án tiến sĩ về v | 4 | +0 | `substr` |
| `rs/FRA` | Orléans — người hướng dẫn luận án tiến sĩ về viễn th | 4 | +0 | `substr` |
| `rs/PRT` | Universidade do Minho — người hướng dẫn luận án tiến | 4 | +0 | `substr` |

## 4. Honest Notes

- **24 HTTP 200 targets unmatched** to existing `@inst` headers (mostly European thesis-supervisor bucket entries in `FRA`, `CZE`, `SWE`, `DEU` where the lab name is distinct from the university bucket header).
- **24 failed probes** (strict verified TLS / HTTP 403 / 503 / timeout / DNS; never bypassed):

| Target ID | Field/ISO | Error | Attempted URL |
|---|---|---|---|
| `RS_FRA_PARIS_AGROPARISTECH_MIA` | `rs/FRA` | `URLError: [WinError 10061] No connection could be made because the target machine actively refused it` | https://mia-ps.inrae.fr/trombinoscope |
| `RS_FRA_RENNES_GEOSCIENCES_TECTONIQUE` | `rs/FRA` | `URLError: timed out` | https://geosciences.univ-rennes.fr/tectonique |
| `RS_POL_US_INOZ` | `rs/POL` | `URLError: timed out` | https://us.edu.pl/instytut/inoz/en/pracownikinoz/ |
| `SAT_FRA_LILLE_IEMN` | `sat/FRA` | `URLError: [Errno 11001] getaddrinfo failed` | https://www.iemn.fr/la-recherche/les-groupes/groupe-puissance/members |
| `SAT_FRA_CRETEIL_LISA` | `sat/FRA` | `URLError: timed out` | https://lisa.u-pec.fr/en/composition-sp-7851/userslist/Annuaire.html |
| `RS_FRA_LEMANS_UNIV` | `rs/FRA` | `HTTP 503` | https://eso.cnrs.fr/fr/annuaire/geographes |
| `RS_FRA_INSA_RENNES_IETR` | `rs/FRA` | `URLError: timed out` | https://www.ietr.fr/membres-de-lequipe-scee |
| `RS_PRT_NOVA_CENSE` | `rs/PRT` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.cense.fct.unl.pt/people |
| `RS_PRT_UTAD_CITAB` | `rs/PRT` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.citab.utad.pt/the-centre/members |
| `RS_POL_UP_POZNAN_RS` | `rs/POL` | `HTTP 403` | https://wisim.up.poznan.pl/wydzial/katedry/katedra-melioracji-ksztaltowania-srodowiska-i-gospodarki-przestrzennej/struktura-pracownicy |
| `RS_POL_UPWR_IGIG` | `rs/POL` | `URLError: [WinError 10054] An existing connection was forcibly closed by the remote host` | https://www.igig.up.wroc.pl/?menu=Pracownicy |
| `RS_CZE_MUNI_GEO` | `rs/CZE` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.muni.cz/en/about-us/organizational-structure/faculty-of-science/315030-deptof-geography |
| `SAT_FRA_INSA_LYON_CITI` | `sat/FRA` | `HTTP 503` | https://www.ampere-lab.fr/fr/page/membres-ais |
| `SAT_FRA_ENSAM_PARIS` | `sat/FRA` | `HTTP 503` | https://pimm.artsetmetiers.fr/annuaire |
| `RS_USA_PRINCETON_HMEI_CEE` | `rs/USA` | `HTTP 403` | https://environment.princeton.edu/people/ |
| `RS_USA_CORNELL_EAS_SIPS` | `rs/USA` | `HTTP 403` | https://www.duffield.cornell.edu/eas/faculty-staff/ |
| `RS_USA_UMASS_MIRSL` | `rs/USA` | `HTTP 403` | https://www.umass.edu/microwave-remote-sensing/people/faculty-and-researchers |
| `RS_USA_UMN_RSGAL` | `rs/USA` | `HTTP 403` | https://rs.umn.edu/people/faculty |
| `RS_USA_SCRIPPS_RS` | `rs/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://scripps.ucsd.edu/people/faculty |
| `EARTH_USA_BIGELOW` | `earth/USA` | `URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1006)` | https://www.bigelow.org/about/people/ |
| `EARTH_USA_SFSU_ENV` | `earth/USA` | `HTTP 403` | https://www.sfsu.edu/departments/environment/people |
| `EARTH_CAN_LAURENTIAN` | `earth/CAN` | `TimeoutError: The read operation timed out` | https://hes.laurentian.ca/people/merc |
| `EARTH_CAN_UNB_EARTH` | `earth/CAN` | `URLError: timed out` | https://www.unb.ca/fredericton/science/depts/earth-sciences/faculty.html |
| `EARTH_USA_NOAA_GLERL` | `earth/USA` | `URLError: [Errno 11002] getaddrinfo failed` | https://www.glerl.noaa.gov/res/Profiles/ |

## 5. Verification

- `HARD PREFLIGHT ERRORS: 0` across all 15 modified DSL files.
- `node build.cjs` + `node tools/audit.cjs`: **0 hard errors**, `55,583` records, `16,855` unique personal links, `unknown` held at `2,253`.
- `node tools/verify_atlas.cjs --check rs/CAN,rs/FRA,rs/GRC,rs/POL,rs/PRT,rs/USA,sat/FRA,earth/CAN,earth/MEX,earth/USA`: **PASSED**.
