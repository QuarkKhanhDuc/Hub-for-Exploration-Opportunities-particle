# Wave 7G — APAC Strict OS-TLS Recovery Notes

Date: 2026-12-29
Scope: Re-fetched `20` unique APAC `astro` URLs (`13` institutions across `AUS`, `CHN`, `IND`, `JPN`, `KAZ`, `KOR`, `TWN`) that previously failed Python OpenSSL's `unable to get issuer certificate` check, using **Windows Schannel (`curl.exe -sSL --fail --max-time 15`) with 100% strict default TLS verification** (zero `-k`, zero `--insecure`, zero bypasses).

## 1. Schannel Strict TLS Probe Summary

- **Verified live `HTTP 200`:** **`15 / 20` (75.0%)**
- **Failed / skipped (`5 / 20`):**
  - `HTTP 404` (`4`): `NTU Physics` (`enphysics/Faculty.html`, `enphysics/FacultyByField.html`), `HRI` (`people/faculty/`, `academics/physics/astrophysics/`)
  - `Timeout` (`1`): `Nagoya A-Lab` (`a.phys.nagoya-u.ac.jp`)
- **Unparsed live pages (`3` `too_few`):** `APCTP` (navigation menu/tabbed layout), `TMU Physics`, `Zhejiang Univ. Institute for Astronomy` (pure-CJK page).

## 2. Before / After Global Metrics

| Metric | Post-Wave 7F | Post-Wave 7G | Delta |
|---|---:|---:|---:|
| Total researcher records | 59,896 | **60,379** | **+483** *(crossed 60K!)* |
| Unique personal links | 19,578 | **19,867** | **+289** |
| Field/country JSON files | 181 | **182** | **+1** (`astro/KAZ`) |
| SVG country shapes | 179 | **179** | **+0** (`KAZ` already in other fields) |
| `astro/apac` active institutions | 91 | **99** | **+8** |
| `astro/apac` unique people | 4,037 | **4,446** | **+409** *(~74 overlap)* |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | 11 | **11** | **+0** |

Role breakdown (post-Wave 7G):
`staff=22,053`, `emeritus=1,213`, `researcher=11,797`, `postdoc=6,110`, `student=12,002`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+0`); `4,257` Vietnamese strings without English.

Verification: `TOTAL HARD PREFLIGHT ERRORS: 0`, `verify_atlas.cjs --check astro/AUS,astro/IND,astro/JPN,astro/KAZ,astro/TWN` → **`verify_atlas PASSED.`** (`prof 100.0%`, `root 0.0%` on all 5 countries).

## 3. Country-Level `verify_atlas` Results (5 Touched Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `astro/AUS` | 10 | 1,346 | 100.0% | 0.0% |
| `astro/IND` | 24 | 1,238 | 100.0% | 0.0% |
| `astro/JPN` | 29 | 956 | 100.0% | 0.0% |
| `astro/KAZ` *(new in `astro`)* | 1 | 37 | 100.0% | 0.0% |
| `astro/TWN` | 7 | 186 | 100.0% | 0.0% |

## 4. All 8 New `astro/apac` Institutions (`+483` raw people)

1. **`AUS | OzGrav — ARC Centre of Excellence for Gravitational Wave Discovery`:** **`248`** (`Matthew Bailes`, `David McClelland`, `Tamara Davis`, `Yeshe Fenner`, `Tara Murphy`; extracted via `.people-item` cards, stripped trailing ` Dr` / ` Prof`).
2. **`IND | IISER Bhopal — Department of Physics (Astrophysics & Cosmology)`:** **`129`** (`Asif Ali`, `Devesh Negi`, `Sugandha Saxena`, `Surajit Biswas`, `Vivek Kumar`; dropped **140** `BSMS` undergrads + `Roll Number` header from `269 → 129`).
3. **`KAZ | Fesenkov Astrophysical Institute (FAI)`:** **`37`** (`Gauhar Aimanova`, `Yerlan Aimuratov`, `Nosratollah Jafari`, `Vitaliy Kim`, `Anatoly Kusakin`; **new `astro/KAZ`**).
4. **`JPN | Waseda University — Department of Physics (Astrophysics)`:** **`32`** (`Hiroyuki Abe`, `Takao Aoki`, `Tsuyoshi Hasegawa`, `Akio Inoue`, `Takuro Katsufuji`).
5. **`AUS | The University of Queensland — Astrophysics Group`:** **`22`** (`Arshia Anjum`, `Rianna Bell`, `Ashlee Caddell`, `Maddy Cross-Parkin`, `Pratyush Das`).
6. **`TWN | National Taiwan University (NTU) — Graduate Institute of Astrophysics & Dept. of Physics`:** **`8`** (`Kai-Feng Chen`, `Daniel Baumann`, `Jiun-Huei Proty Wu`, `Ting-Wen Lan`, `Chia-Yu Hu`).
7. **`JPN | Osaka University — Theoretical Astrophysics Group (OUTAP)`:** **`4`** (`Zhao Zhang`, `Baboer Iskandar`, `Lissandre Bourrat`, `Tom Lassmann`).
8. **`JPN | Hiroshima University — Hiroshima Astrophysical Science Center (HASC)`:** **`3`** (`Nobuhiro Okabe`, `Atsushi Nishizawa`, `Shota Kisaka`).

## 5. Explicit Scope & Overlap Caveats

- **Clean pure-astronomy / astrophysics / gravitational-wave rosters (`6`):** `OzGrav` (`248`), `FAI Kazakhstan` (`37`), `UQ Astrophysics` (`22`), `NTU GIA` (`8`), `Osaka OUTAP` (`4`), `Hiroshima HASC` (`3`).
- **Broader-than-astro Physics departments (`2`):** `IISER Bhopal Physics` (`129`, faculty + PhD only after removing 140 `BSMS` undergrads), `Waseda Dept. of Physics` (`32`).
- **Cross-institution overlap (auto-deduplicated by `audit.cjs`):** `astro/apac` unique increased `+409` (`4,037 → 4,446`) vs `+483` raw (`~74` people overlap across `OzGrav` / `ASTRO 3D` / home Australian universities, plus joint `NTU GIA` / `LeCosPA` members).

## 6. `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md` (deduplicated `astro/world` is `26,550`; sum of EU+NA+APAC regional uniques is `26,654`):

| Region | Unique People | Active Inst. | Benchmark | Coverage | Gap to 80% |
|---|---:|---:|---:|---:|---:|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **0** *(target met)* |
| `astro/na` | 9,151 | 401 | 11,500 | **79.6%** | **49** *(target: 9,200)* |
| `astro/apac` | 4,446 | 99 | 7,500 | **59.3%** *(+5.5 pp)* | **1,554** *(target: 6,000)* |
| **Combined `EU+NA+APAC`** | **26,654** | **897** | **34,000** | **78.4%** *(+1.2 pp)* | **546** *(target: 27,200)* |

Cumulative `astro/apac` progress across Waves 7B → 7G:
`1,397 (18.6%)` → `2,237 (29.8%)` → `3,225 (43.0%)` → `3,765 (50.2%)` → `3,911 (52.1%)` → `4,037 (53.8%)` → **`4,446 (59.3%)` (+3,049 unique researchers, +40.7 pp)**.
