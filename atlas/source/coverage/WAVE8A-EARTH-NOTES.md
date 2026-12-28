# Wave 8A — Earth Sciences (`earth`) Expansion Notes

Date: 2026-12-29
Scope: Targeted expansion and strict Windows Schannel TLS recovery (`curl.exe -sSL --fail --max-time 15`, zero `-k`/bypass) across **16** flagship `earth` institutions (`8` `APAC` + `8` previously SSL-failed `NA` upgrades) in `fields/earth/countries/`.

## 1. Schannel Strict TLS Probe Summary

- Initial batch (`17` URLs): `10 / 17 HTTP 200` (`58.8%`).
  - Failed/skipped: `HTTP 404` (`4`: `UTAS IMAS`, `NTU EOS`, `UTokyo ERI`, `ANU RSES`), Schannel TLS revocation/issuer error (`2`: `NTU Geosciences`), timeout (`1`: `Univ. of Alabama`).
- Follow-up exact `HKU EPS` subpaths (`3` URLs, replacing the homepage fallback): **`3 / 3 HTTP 200`** (`academic_staff/`, `research_staff/`, `research_postgraduate_students/`).
- Total clean pages processed: **`13 / 20 HTTP 200`**.

## 2. Before / After Global & `earth` Metrics

| Metric | Post-Wave 7H | Post-Wave 8A | Delta |
|---|---:|---:|---:|
| Total researcher records | 61,088 | **61,292** | **+204** |
| Unique personal links | 20,126 | **20,283** | **+157** |
| `earth/apac` active institutions | 20 | **23** | **+3** |
| `earth/apac` unique people | 847 | **975** | **+128** |
| `earth/na` unique people | 8,015 | **8,075** | **+60** |
| `earth/na` Root URL % | 22.3% | **20.0%** | **-2.3 pp** |
| `earth/world` unique people | 15,454 | **15,642** | **+188** |
| `earth/world` Root URL % | 11.5% | **10.3%** | **-1.2 pp** |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| Single-word names | 30 | **30** | **+0** |
| Intra-institution subset near-dups | 14 | **14** | **+0** |

Role breakdown (post-Wave 8A):
`staff=22,341`, `emeritus=1,213`, `researcher=12,021`, `postdoc=6,189`, `student=12,324`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

Verification: `TOTAL HARD PREFLIGHT ERRORS: 0`; `verify_atlas.cjs --check earth/CHN,earth/JPN,earth/USA` → **`verify_atlas PASSED.`**

## 3. Country-Level `verify_atlas` Results (3 Touched `earth` Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `earth/CHN` | 2 | 25 | 100.0% | 0.0% |
| `earth/JPN` | 6 | 506 | 100.0% | 0.0% |
| `earth/USA` | 263 | 6,219 | 87.2% | 12.8% |

## 4. Institutions Added & Upgraded

### 3 New `earth/apac` Institutions (`+143` raw people)

- **`JPN | Kyoto University — Division of Earth and Planetary Sciences`:** **`81`** (`Bogdan Enescu`, `Keiichi Ishioka`, `Yoshihiro Kaneko`, `Takahito Kazama`, `Keiko Kuge`)
- **`JPN | Kyoto University — Disaster Prevention Research Institute (DPRI)`:** **`47`** (`Ryosuke Uzuoka`, `Yuki Sakai`, `Norio Maki`, `Takahiro Sayama`, `Shigeru Ohtsuru`)
- **`CHN | The University of Hong Kong (HKU) — Department of Earth and Planetary Sciences`:** **`15`** *(Hong Kong mapped under `CHN`; extracted via `.content-box .name-box` from `academic_staff/` + `research_staff/`, avoiding news-card leakage; `Ian Cawood`, `Ruihong Chang`, `Houbin Chen`, `Chen Jianan`, `Cui Duo`)*

### 7 Upgraded `earth/na` Institutions (`+61` new people, `+177` profile URLs, `-206` root URLs)

- `USA | Florida State University — Dept. of Earth, Ocean & Atmospheric Science`: `+7`, **`url+50`**, **`root-54`**
- `USA | UCSD — Scripps Institution of Oceanography`: **`+20`**, **`url+36`**, **`root-41`**
- `USA | Bigelow Laboratory for Ocean Sciences`: **`+18`**, **`url+20`**, **`root-24`**
- `USA | UC Irvine — Dept. of Earth System Science`: `+0`, **`url+25`**, **`root-29`**
- `USA | University of Oregon — Dept. of Earth Sciences`: **`+16`**, **`url+17`**, **`root-21`**
- `USA | Brown University — DEEPS`: `+0`, **`url+15`**, **`root-19`**
- `USA | UC Riverside — Dept. of Earth and Planetary Sciences`: `+0`, **`url+14`**, **`root-18`**

## 5. Next Logical Step for `earth/apac`

All 3 newly added `earth/apac` institutions are pure Earth & Planetary Sciences / Geophysics / Disaster-Hazard research units (no unrelated departments). To push `earth/apac` (`975`, `23` insts) sharply higher, the highest-value remaining targets are **China (`IGGCAS`, `IAP CAS`, `PKU SESS`, `Nanjing SESE`)**, **Japan (`AORI UTokyo`, `JAMSTEC`, `Hokkaido EPS`)**, **South Korea (`KOPRI`, `KIGAM`, `Yonsei/Pusan`)**, **India (`IITM Pune`, `NGRI`, `NIO Goa`)**, **Australia (`CSIRO`, `UTAS IMAS`, `Monash`, `Macquarie`)**, and **New Zealand (`GNS Science`, `NIWA`)** — ideally via a Gemini Web JSON batch with verified live subpaths.
