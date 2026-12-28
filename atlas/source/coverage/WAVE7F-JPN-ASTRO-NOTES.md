# Wave 7F — Japan All-In (`astro/JPN`) Ingestion Notes

Date: 2026-12-29
Scope: Targeted expansion across major Japanese astronomy, astrophysics, cosmology, cosmic-ray, and planetary-science groups (`14` targets, `26` initial URLs + verified subpaths).

## 1. Key Technical Discovery (Strict Verified TLS)

- Python's bundled OpenSSL rejected several Japanese `.ac.jp` / `.jp` HTTPS endpoints with `unable to get issuer certificate` (missing intermediate CA chain such as NII UPKI / SECOM).
- Fetching those same URLs via **Windows Schannel** (`Invoke-WebRequest` / `curl.exe` with default **100% strict verified TLS** — zero `-k`, zero `-SkipCertificateCheck`, zero bypass) succeeded cleanly with `HTTP 200` for:
  - `UTokyo — Institute of Astronomy (IoA, Mitaka & Kiso)` (`staff.php`, `student.php`, `staff_kiso.php`)
  - `UTokyo — Theoretical Astrophysics Group (UTAP)` (`member.html`)
  - `Kyoto University — Theoretical Astrophysics Group (TAP)` (`intro/members-e.php`, resolved via frameset `contents-e.html`)
  - `Kyoto University — Cosmic Ray Laboratory (CR)` (`member/index.html`)
  - `Institute of Science Tokyo — Earth-Life Science Institute (ELSI)` (`en/members/researchers/`)
  - `Kanazawa University — High-Energy Astrophysics Group (ARC-SAT)` (`member/`)
- **Strictly respected blockers (not bypassed):**
  - `Saitama HEAL` (`HTTP 403`)
  - `GUAS / SOKENDAI` (`CRYPT_E_REVOCATION_OFFLINE` on Schannel)
  - `RIKEN iTHEMS / ABBL` (timeout / DNS)
  - `Tohoku PPARC`, `ALMA EA-ARC` (timeout)
  - `Waseda` (connection closed / DNS), `Nagoya ISEE / U-Lab`, `Hiroshima HASC`, `Kyoto DoA`, `Kyushu` (`404` on guessed subpaths)

## 2. Before / After Global & Japan Metrics

| Metric | Post-Wave 7E | Post-Wave 7F | Delta |
|---|---:|---:|---:|
| Total researcher records | 59,728 | **59,896** | **+168** |
| Unique personal links | 19,534 | **19,578** | **+44** |
| `astro/JPN` active institutions | 20 | **26** | **+6** |
| `astro/JPN` raw people | 749 | **917** | **+168** |
| `astro/apac` active institutions | 85 | **91** | **+6** |
| `astro/apac` unique people | 3,911 | **4,037** | **+126** *(~42 joint-appt overlap)* |
| `unknown` role count | 2,253 | **2,253** | **+0** |
| Hard errors (`audit.cjs`) | 0 | **0** | **+0** |
| New `registry_bucket`s | 0 | **0** | **+0** |
| Single-word names | 30 | **30** | **+0** |
| Programme institution variants | 0 | **0** | **+0** |
| Intra-institution subset near-dups | 11 | **11** | **+0** |

Role breakdown (post-Wave 7F):
`staff=21,949`, `emeritus=1,213`, `researcher=11,709`, `postdoc=6,068`, `student=11,753`, `unknown=2,253`, `guest=2,304`, `tech=2,647`.

I18N: `20,833` entries (`+0`); `4,256` Vietnamese strings without English.

Verification: `TOTAL HARD PREFLIGHT ERRORS: 0`, `verify_atlas.cjs --check astro/JPN` → **`verify_atlas PASSED.`** (`prof 100.0%`, `root 0.0%`).

## 3. All 6 New Japanese Institutions (`+168` raw people)

1. `The University of Tokyo — Institute of Astronomy (IoA, Mitaka & Kiso)` — **`60`** (`Kotaro Kohno`, `Takashi Miyata`, `Kentaro Motohara`, `Takeo Minezaki`, `Naoto Kobayashi`, `Shigeyuki Sako`; excludes `Technical Specialist`)
2. `Kyoto University — Cosmic Ray Laboratory (CR)` — **`38`** (`Tsuru Takeshi`, `Enoto Teruaki`, `Takada Atsushi`, `Tsuji Naoki`, `Yoneda Hiroki`, `Takeda Tomoshi`; excludes `OB/OG`, `B1–B4`, admin/tech)
3. `Institute of Science Tokyo — Earth-Life Science Institute (ELSI)` — **`20`** (`Yasuhito Sekine`, `John Hernlund`, `Tomoaki Matsuura`, `Kosuke Fujishima`, `Hidenori Genda`, `Shinji Masuda`)
4. `The University of Tokyo — Theoretical Astrophysics Group (UTAP)` — **`18`** (`Naoki Yoshida`, `Kohta Murase`, `Kana Moriwaki`, `Chinami Kato`, `Erika Ogata`, `Sebastien Peirani`)
5. `Kyoto University — Theoretical Astrophysics Group (TAP)` — **`17`** (`Takahiro Tanaka`, `Takashi Hosokawa`, `Naoki Seto`, `Yoshiyuki Yamada`, `Hiroki Takeda`, `Hidetoshi Omiya`)
6. `Kanazawa University — High-Energy Astrophysics Group (ARC-SAT)` — **`15`** (`D. Yonetoku`, `M. Arimoto`, `T. Sawano`, `M. Kimura`, `D. Sato`, `N. Ogino`)

## 4. Scope Note

- **5 of 6** units (`UTokyo IoA`, `UTokyo UTAP`, `Kyoto TAP`, `Kyoto CR`, `Kanazawa ARC-SAT`) are **100% pure astronomy / astrophysics / cosmology / high-energy astrophysics** rosters.
- **`ELSI` (`20`)** is interdisciplinary astrobiology/planetary formation/geosciences/origins-of-life (about half planetary/astrobiology, half biochemistry/geosciences).
- **Cross-institution overlap:** `astro/apac` unique increased `+126` vs `+168` raw (`~42` overlap cleanly deduplicated by `audit.cjs` — mainly joint appointments between `UTokyo DoA / Kavli IPMU / RESCEU / IoA / UTAP` and `Kyoto`).
- **Remaining gaps inside Japan:** `RIKEN (ABBL / iTHEMS)`, `Nagoya ISEE / U-Lab / Uir-Lab`, `Hiroshima HASC`, `Kyushu`, `Tohoku PPARC`, `Waseda`, `Saitama HEAL`, plus deeper coverage of `NAOJ` (`69`) and `Kyoto DoA` (`11`).

## 5. `astro` Coverage vs R&D Benchmarks (Target: 80%)

Regional unique counts from `coverage/AUDIT-REPORT.md` (deduplicated `astro/world` is `26,164`; sum of EU+NA+APAC regional uniques is `26,245`):

| Region | Unique People | Active Inst. | Benchmark | Coverage | Gap to 80% |
|---|---:|---:|---:|---:|---:|
| `astro/eu` | 13,057 | 397 | 15,000 | **87.0%** | **0** *(target met)* |
| `astro/na` | 9,151 | 401 | 11,500 | **79.6%** | **49** *(target: 9,200)* |
| `astro/apac` | 4,037 | 91 | 7,500 | **53.8%** *(+1.7 pp)* | **1,963** *(target: 6,000)* |
| **Combined `EU+NA+APAC`** | **26,245** | **889** | **34,000** | **77.2%** *(+0.4 pp)* | **955** *(target: 27,200)* |

Total Atlas is now at **59,896** records — only **104** records shy of **60,000**.
