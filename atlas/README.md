# Space-Verse Atlas on HEO

This directory contains the HEO-hosted interactive map and a source snapshot merged from [Space-Verse Atlas](https://github.com/luongdinhlinhchi-bot/Space-Verse-Atlas) (`bilingual` and `north-america` branches) with the repository owner's permission.

The snapshot merges upstream `bilingual` commit `79e3da5` (European updates, coverage reports, and Earth Sciences field) with upstream `north-america` commit `19f7d68` (North America map across `CAN`/`MEX`/`USA`, US state-level rendering, and `sat`/`rs`/`earth` datasets). The rebuilt app supports bilingual UI (`vi` / `en`, `?lang=vi|en`), four research fields (`?field=astro`, `?field=sat`, `?field=rs`, `?field=earth`), and three regions (`?region=eu`, `?region=na`, `?region=world`). The original repository README, country data, field datasets, merged translations, source notes, geometry, build script, and tools are preserved in `source/`. The nested `.git` directory is omitted.

## Master-programme mode (HEO addition)

The HEO copy adds a second map mode, **Chương trình thạc sĩ** (`index.html?mode=prog`), synchronized with the four-field switch (`astro`, `sat`, `rs`, `earth`) and three-region switch (`eu`, `na`, `world`). Currently populated programmes cover European institutions in astrophysics/astronomy/cosmology and remote sensing. It is not part of the upstream Space-Verse Atlas, so `source/` diverges from the upstream branches in these files:

- `source/programmes.json`: the canonical programme list. Rows with `origin: "sheet"` come from the HEO sheet (tab *Master*); rows with `origin: "added"` were found on official university pages. Each row needs an official `url` and `sources`. `scope` is `programme` (an astro master's), `track` (a named astro track in a physics master's) or `physics` (a general physics master's with astro courses or labs). A row can also carry `status: "paused"` with a `statusNote`. Joint programmes list one `sites` entry per partner university. `cityId` reuses an Atlas city's coordinates.
- `source/programmes.cjs`: validates the list, groups sites by country and city, and writes `source/PROGRAMMES-SOURCES.md`, a review report that keeps sheet rows and added rows separate and lists excluded programmes with reasons.
- `source/build.cjs` and `source/template.html`: add the mode toggle, programme pins and cards, and the cross-links between a city's researchers and its programmes. Researcher-mode data is unchanged.

To add or fix a programme, edit `source/programmes.json` and rebuild. To add a batch of researched rows, run `python3 tools/add_programmes.py <file.json>` from `source/`. It skips duplicates and clears matching rows from the excluded list. Unknown tuition fees or deadlines are written as `chưa rõ` and never guessed.

## Rebuild

From this directory, run:

```powershell
Set-Location source
New-Item -ItemType Directory -Path dist -Force | Out-Null
node build.cjs
Copy-Item dist/index.html ../index.html -Force
```

`index.html` is the generated, self-contained app served by the HEO site. D3.js is used by the source build script; its ISC license is recorded in `../licenses/ISC-D3.txt` and in the HEO third-party notices.
