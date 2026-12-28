# Wave 7H — 80% `astro` Milestone Push Notes

Date: 2026-12-29
Scope: Combined **19 strict Windows Schannel TLS fetches** (`18` Wave 7B `NA` SSL-failed URLs + `TWN NTHU IoA`, **`19 / 19 HTTP 200`**!) and **6 cached Wave 7B `NA` `HTTP 200` targets** (`13` pages, zero network calls) = **`32 / 32 HTTP 200` pages across `17` targets**. Resulted in **12** expanded `NA` institutions (**`+709` raw people, `+9` URLs, `-29` root URLs**), officially pushing `astro` past **80%** both combined (`EU+NA+APAC`: **`80.5%`**) and deduplicated globally (`astro/world`: **`27,250`**).

## 1. Before / After Global Metrics

| Metric | Post-Wave 7G | Post-Wave 7H | Delta |
|---|---:|---:|---:|
| Total researcher records | 60,379 | **61,088** | **+709** *(crossed 61K!)* |
| Unique personal links | 19,867 | **20,126** | **+259** *(crossed 20K!)* |
| `astro/na` unique people | 9,151 | **9,853** | **+702** *(~7 overlap)* |
| `astro/world` unique people | 26,550 | **27,250** | **+700** |
| Field/country JSON files | 182 | **182** | **+0** |
| SVG country shapes | 179 | **179** | **+0** |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** (`149` rs/eu, `38` sat/eu unchanged) |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | 11 | **14** | **+3** *(nickname/middle-name pairs below)* |

Role breakdown (post-Wave 7H):
`staff=22,226`, `emeritus=1,213`, `researcher=11,938`, `postdoc=6,186`, `student=12,321`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+0`); `4,257` Vietnamese strings without English.

Verification: `TOTAL HARD PREFLIGHT ERRORS: 0`; `verify_atlas.cjs --check astro/CAN,astro/MEX,astro/USA` → **`verify_atlas PASSED.`**

## 2. Country-Level `verify_atlas` Results (3 Touched Countries)

| Country | Active Inst. | People (raw) | Profile URL % | Root URL % |
|---|---:|---:|---:|---:|
| `astro/CAN` | 49 | 899 | 79.0% | 21.0% |
| `astro/MEX` | 30 | 780 | 80.0% | 20.0% |
| `astro/USA` | 322 | 8,305 | 86.2% | 13.8% |

## 3. All 12 Expanded Institutions (`+709` raw people, `+9` URLs, `-29` roots)

- `USA | UCLA – Department of Physics and Astronomy`: **`+230`**, `-3` roots *(via `<h5>` card selector; `Paulo Alves`, `Katsushi Arisaka`, `Michalis Bachtis`, `Zvi Bern`, `Dolores Bozovic`)*
- `USA | University of Notre Dame – Dept. of Physics and Astronomy`: **`+200`** *(cached Wave 7B recovery; `Tan Ahn`, `Ani Aprahamian`, `Badih Assaf`, `Daniel Bardayan`, `Matthew Becker`)*
- `USA | UC Santa Barbara – Department of Physics & KITP`: **`+126`** *(`Francisco Acosta`, `Jeffrey Ahlers`, `Chami Amarasinghe`, `Moira Andrews`, `Ian Banta`)*
- `MEX | UNAM – Instituto de Ciencias Nucleares (ICN)`: **`+86`**, `+4` URLs, `-12` roots *(`Adrián Lara Tlaxcala`, `Aldo Zetina Lopez`, `Antonio Paz`, `Anuar Idrissov`, `Bryan Eduardo Martínez Pastor`)*
- `USA | NASA Goddard Space Flight Center (GSFC) – Astrophysics`: **`+36`**, `+4` URLs *(cached Wave 7B recovery)*
- `USA | University of Central Florida — Planetary Sciences`: **`+19`** *(`Yanga Fernández`, `Shawn Wright`, `Ryan Ogliore`, `Richard Jerousek`, `Prateek Tripathi`)*
- `USA | UC Berkeley – Department of Astronomy`: **`+5`**, `-5` roots *(`Jenny Bergner`, `Josh Bloom`, `Steven Kahn`, `Burkhard Militzer`, `Dan Weisz`)*
- `USA | University of Alaska Fairbanks – Physics & Geophysical Institute`: **`+5`** *(cached Wave 7B recovery)*
- `USA | UC Irvine – Dept. of Physics and Astronomy`: **`+2`** *(`Steve Barwick`, `Aomawa Shields`)*
- Root-URL / link-only upgrades (`+0` people): `LANL CTA` (`-4` roots), `UC Riverside` (`-3` roots), `McGill Trottier Space Institute` (`+1` URL, `-2` roots)

### Skipped / Guarded Targets

- `ASTRO_USA_SWRI_BOULDER`: guarded in `SKIP_IDS` after dry-run caught 4 job-title strings (`Principal IT Specialist`, etc.) instead of person names.
- `ASTRO_TWN_NTHU_IOA`: returned `HTTP 200` (`95 KB`) via strict Schannel, but content was primarily Traditional Chinese navigation/news without extractable Latin names (`0` extracted; never invented pinyin).

## 4. Explicit Scope & Quality Caveats

- **3 new subset near-duplicates** flagged in `AUDIT-REPORT.md` (`11 → 14`, all nickname / middle-name pairs across merged sources):
  - `astro/USA`: UCLA — `"Sam Yee"` vs `"Samuel 'Sam' Yee"`
  - `astro/USA`: UC Santa Barbara — `"S. Peng Oh"` vs `"Siang Peng Oh"`
  - `astro/USA`: University of Notre Dame — `"Arielle Phillips"` vs `"Lara Arielle Phillips"`
- **Scope note:** `UCLA` (`+230`), `Notre Dame` (`+200`), `UCSB` (`+126`), and `UNAM ICN` (`+86`) include whole-department Physics/Nuclear Science faculty and students alongside astrophysics/cosmology groups; `NASA GSFC` (`+36`), `UCF Planetary` (`+19`), and `UC Berkeley Astronomy` (`+5`) are pure astrophysics/planetary science.

## 5. Final `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md`:

| Region | Unique People | Active Inst. | Benchmark | Coverage | Status |
|---|---:|---:|---:|---:|---|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **TARGET MET** |
| `astro/na` | 9,853 | 401 | 11,500 | **85.7%** | **TARGET MET** *(+653 above 80%)* |
| `astro/apac` | 4,446 | 99 | 7,500 | **59.3%** | `+40.7 pp` since pre-Wave 7B (`18.6%`) |
| **Combined `EU+NA+APAC`** | **27,356** | **897** | **34,000** | **80.5%** | **TARGET MET** *(+156 above 27,200)* |
| `astro/world` *(deduplicated)* | **27,250** | **901** | — | — | **Also > 27,200** |
