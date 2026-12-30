# Australia & New Zealand (`astro`) Sweep Tracker

Completed: **2026-12-30**
Scope: Exhaustive live `HTTP 200` sweep of active `postdoc+` Astronomy, Astrophysics, Cosmology, Radio Astronomy, Gravitational-Wave, Exoplanet, and Space Physics researchers across **New Zealand (`NZL`)** and **Australia (`AUS`)**.

## Summary

| Country | Inst. (Before → After) | Entries (Before → After) | Delta | `profile` % | Root URL % |
|---|---:|---:|---:|---:|---:|
| `astro/NZL` | 1 → **5** (`+4`) | 3 → **35** | **`+32` (`+1,067%`)** | **100.0%** | **0.0%** |
| `astro/AUS` | 10 → **12** (`+2`) | 1,346 → **1,370** | **`+24`** (`+23` brand-new unique) | **100.0%** | **0.0%** |

## Added & Upgraded Institutions

### New Zealand (`astro/NZL`)

| Action | Institution | City | People (Before → After) | Coverage | Source |
|---|---|---|---:|---|---|
| UPGRADE (in-place) | University of Auckland — Te Pūnaha Ātea / Dept. of Physics | Auckland | 3 → **14** (`+11`) | `full` | `profiles.auckland.ac.nz` (astrophysics & astronomy) + `gravity.ac.nz/people/` |
| NEW | University of Canterbury — School of Physical & Chemical Sciences | Christchurch | 0 → **8** (`+8`) | `full` | `profiles.canterbury.ac.nz` + `gravity.ac.nz/people/` (excl. emeriti/retired: Hearnshaw, Cottrell, Baggaley, Weddell) |
| NEW | Victoria University of Wellington — SCPS (Astrophysics & Cosmology) | Wellington | 0 → **5** (`+5`) | `full` | `people.wgtn.ac.nz` + `gravity.ac.nz/people/` |
| NEW | University of Otago — Gravitation, Cosmology & Space Physics | Dunedin | 0 → **4** (`+4`) | `partial` | `gravity.ac.nz/people/` (`otago.ac.nz` returns `403`, so kept `partial`) |
| NEW | AUT — Institute for Radio Astronomy and Space Research (IRASR) | Auckland | 0 → **4** (`+4`) | `partial` | `academics.aut.ac.nz` + `gravity.ac.nz/people/` (`irasr.aut.ac.nz` returns `403`, so kept `partial`) |

### Australia (`astro/AUS`)

| Action | Institution | City | People (Before → After) | Coverage | Source |
|---|---|---|---:|---|---|
| NEW | University of Tasmania (UTAS) — Astronomy & Radio Astronomy | Hobart | 0 → **18** (`+18`, `17` new unique) | `full` | `discover.utas.edu.au` (astrophysics, astronomy & radio astronomy; excl. emeriti Dickey, McCulloch, Hamilton, adjunct Kym Hill, and non-astro Reading, van Ommen, Forbes) |
| NEW | Manly Astrophysics | Sydney | 0 → **5** (`+5`, all new unique) | `full` | `manlyastrophysics.org/AboutUs/index.html` (excl. external Research Committee members) |
| UPGRADE (in-place) | The University of Queensland — Astrophysics Group | Brisbane | 22 → **23** (`+1`) | `partial` | `smp.uq.edu.au/research/astrophysics/people` (+`Sarah Sweet`, Senior Lecturer) |

## WAF-Blocked / Unreachable Institutions (Honestly Skipped — No Bypass)

The following major Australian & NZ institutions blocked automated HTTP requests (`403`/`406`/bot-check/DNS/timeout) and remain incomplete unless inspected interactively (e.g. via `/browser`):

- **`AUS`**:
  - **CSIRO Space & Astronomy / ATNF**: `atnf.csiro.au/people/`, `csiro.au/.../space-and-astronomy` (`403`), `people.csiro.au/api/search` (`404`).
  - **Monash University (MoCA)**: `monash.edu/.../moca/people`, `research.monash.edu` (`403`), `astro.monash.edu` (`200` 495B shell).
  - **Macquarie University & AAO**: `mq.edu.au`, `researchers.mq.edu.au`, `aao.gov.au` (`403`), `ast.mq.edu.au` (DNS error).
  - **The University of Melbourne (Astrophysics)**: `physics.unimelb.edu.au/research/astrophysics` (`403`), `findanexpert.unimelb.edu.au` (1 KB bot-check shell).
  - **Western Sydney University / UniSQ / Griffith / Newcastle**: `westernsydney.edu.au` (`406`), `researchdirect.westernsydney.edu.au` (timeout), `newcastle.edu.au` (`403`), `experts.griffith.edu.au` (`200` 2 KB shell), `research.unisq.edu.au` (DNS error).
- **`NZL`**:
  - `otago.ac.nz/physics/people` (`403`), `irasr.aut.ac.nz/people` (`403`), `wgtn.ac.nz/scps/about/staff` (`403`), `canterbury.ac.nz/.../people` (`406`). (Core NZ astronomers at these universities were cleanly captured via public `gravity.ac.nz` and Symplectic Discovery portals instead.)

## Verification

- `node build.cjs` and `node tools/verify_atlas.cjs --check astro/NZL --check astro/AUS`: **PASSED (`VERIFY_EXIT=0`)**.
- Verified **241 field/country JSON files**, **`0` invalid city coords**, **`AUDIT-REPORT.md` hard errors: `0`**.
- `0` new subset near-dups (`23` unchanged), `0` new single-word names (`43` unchanged).
