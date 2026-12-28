# Wave 6A Notes — Master's Programmes Global Expansion (+106 Programmes)

Date: 2026-12-28
Inputs: 9 Gemini Web JSON batches (`gemini-code-1798464217350.json` through `1798464297445.json`, **106 programmes total**).
Target: `F:\spaceweb\mainweb\atlas\source\programmes.json` (`189 → 295`, **0 duplicates, 0 invalid entries, 0 missing coordinates**).

## 1. Before / After Summary

| Metric | Pre-Wave 6A | Post-Wave 6A | Delta |
|---|---:|---:|---:|
| Total Master's programmes | 189 | **295** | **+106** |
| Countries covered | 29 (EU only) | **44** (EU + NA + APAC) | **+15** |
| Programme inst. name variants | 0 | **0** *(fixed `ETH Zurich` → `ETH Zürich`)* | **0** |
| Hard audit errors | 0 | **0** | **0** |
| Unknown tuition | 103/189 (54.5%) | 122/295 (41.4%) | — |
| Unknown deadline | 87/189 (46.0%) | 102/295 (34.6%) | — |

## 2. Coverage by Field & Region (Post-Wave 6A)

*(Note: pre-Wave 6A had **0** `sat`, **0** `earth`, **0** `na`, and **0** `apac` programmes.)*

| Field | Region | Programmes |
|---|---|---:|
| `astro` | `eu` | **178** |
| `astro` | `na` | **13** |
| `astro` | `apac` | **14** |
| `astro` | `world` | **204** |
| `sat` | `eu` | **26** |
| `sat` | `na` | **9** |
| `sat` | `apac` | **8** |
| `sat` | `world` | **42** |
| `rs` | `eu` | **61** |
| `rs` | `na` | **6** |
| `rs` | `apac` | **9** |
| `rs` | `world` | **74** |
| `earth` | `eu` | **26** |
| `earth` | `na` | **8** |
| `earth` | `apac` | **6** |
| `earth` | `world` | **39** |

## 3. Countries Covered (44)

`AUS, AUT, BEL, BGR, CAN, CHE, CHN, CZE, DEU, DNK, ESP, EST, FIN, FRA, GBR, GRC, GRL, HRV, HUN, IND, IRL, ISL, ITA, JPN, KOR, LTU, LUX, MEX, MLT, NLD, NOR, NZL, POL, PRT, ROU, SGP, SRB, SVK, SVN, SWE, TWN, UKR, USA, VNM`

## 4. Verification

- `node build.cjs` + `node tools/audit.cjs`: **0 errors, 4 subset near-dups, 30 single-word names, 0 prog inst variants**.
- `node tools/verify_atlas.cjs`: **PASSED** (`2.06 MB` `index.html`, `179` SVG shapes, `177` field/country JSON files, `0` invalid coords, `55,583` researcher rows untouched, `unknown` held at `2,253`).
