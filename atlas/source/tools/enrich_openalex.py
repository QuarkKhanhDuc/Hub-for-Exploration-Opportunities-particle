#!/usr/bin/env python3
"""Verify Atlas researchers and enrich them with research topics via OpenAlex CLI.

Strictly uses the literature-search-openalex CLI (no raw HTTP calls) and caches
institution resolutions and author matches persistently so runs are resumable.

Usage:
    python tools/enrich_openalex.py --countries FIN
    python tools/enrich_openalex.py --countries FIN,CHE --fields astro,earth,rs,sat
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

SOURCE_DIR = Path(__file__).resolve().parent.parent
ATLAS_DIR = SOURCE_DIR.parent
DATA_FIELDS_DIR = ATLAS_DIR / "data" / "fields"
INST_CACHE_PATH = SOURCE_DIR / "openalex-inst-cache.json"
ENRICH_PATH = SOURCE_DIR / "openalex-enrichment.json"

OPENALEX_CLI = Path(
    r"C:\Users\HP\.gemini\config\plugins\scientific-literature\skills\literature_search_openalex\scripts\openalex_cli.py"
)

ISO3_TO_ISO2 = {
    "FIN": "FI", "SWE": "SE", "NOR": "NO", "DNK": "DK", "ISL": "IS",
    "CHE": "CH", "DEU": "DE", "FRA": "FR", "GBR": "GB", "IRL": "IE",
    "NLD": "NL", "BEL": "BE", "LUX": "LU", "AUT": "AT", "ITA": "IT",
    "ESP": "ES", "PRT": "PT", "POL": "PL", "CZE": "CZ", "SVK": "SK",
    "HUN": "HU", "ROU": "RO", "BGR": "BG", "GRC": "GR", "HRV": "HR",
    "SVN": "SI", "EST": "EE", "LVA": "LV", "LTU": "LT", "UKR": "UA",
    "USA": "US", "CAN": "CA", "MEX": "MX", "JPN": "JP", "CHN": "CN",
    "KOR": "KR", "TWN": "TW", "AUS": "AU", "NZL": "NZ", "IND": "IN",
    "SGP": "SG", "THA": "TH", "IDN": "ID", "VNM": "VN", "KAZ": "KZ",
}

ISO3_TO_NAME = {
    "FIN": "Finland", "SWE": "Sweden", "NOR": "Norway", "DNK": "Denmark",
    "CHE": "Switzerland", "DEU": "Germany", "FRA": "France", "GBR": "United Kingdom",
    "USA": "United States", "CAN": "Canada", "JPN": "Japan", "AUS": "Australia",
}

INST_ALIASES = {
    "Helsingin yliopisto": "University of Helsinki",
    "Turun yliopisto": "University of Turku",
    "Oulun yliopisto": "University of Oulu",
    "Aalto-yliopisto": "Aalto University",
    "Tampereen yliopisto": "Tampere University",
    "Jyväskylän yliopisto": "University of Jyväskylä",
    "Itä-Suomen yliopisto": "University of Eastern Finland",
}

FIELD_KEYWORDS = {
    "astro": (
        "astronom", "astrophys", "cosmolog", "galax", "exoplanet", "planet",
        "solar", "stellar", "star ", "stars", "black hole", "pulsar", "neutron",
        "supernova", "gravitational wave", "cosmic", "interstellar", "space plasma",
        "magnetospher", "heliospher", "ionospher", "aurora", "comet", "asteroid",
        "meteor", "gamma-ray", "x-ray", "radio telescope", "high energy physics",
        "nuclear and high energy", "dark matter", "astroparticle", "relativity",
        "space weather", "coronal", "interferometr", "optical instrument",
        "astronomical", "astrometry", "quasar", "agn", "cmb", "nebul", "orbital",
    ),
    "earth": (
        "earth", "atmospher", "climate", "meteorolog", "ocean", "hydrolog",
        "geolog", "geophys", "seism", "volcan", "glaci", "cryospher", "aerosol",
        "ecosystem", "carbon", "greenhouse", "biogeochem", "soil", "forest",
        "ecological", "environmental", "water", "river", "arctic", "paleoclim",
        "boundary layer", "air quality", "stratospher", "tropospher", "peatland",
        "methane", "ecohydrolog", "tectonic", "mineral", "sediment", "geochem",
        "remote sensing", "global and planetary change", "turbulence", "cloud",
        "radiation", "bioaerosol", "atmospheric chemistry",
    ),
    "rs": (
        "remote sensing", "satellite", "lidar", "radar", "sar", "insar",
        "photogrammet", "geodesy", "geodetic", "gnss", "gps", "gis", "geospatial",
        "earth observation", "hyperspectral", "multispectral", "laser scanning",
        "cartograph", "mapping", "spatial", "land cover", "forest", "cryospher",
        "ocean color", "altimetr", "gravity", "gravimetr", "geoinform", "topograph",
        "navigation", "positioning", "point cloud", "earth surface", "image",
        "environmental", "climate", "atmospher", "hydrolog", "ice sheet", "glaci",
        "synthetic aperture", "radar interfer",
    ),
    "sat": (
        "satellite", "spacecraft", "aerospace", "cubesat", "nanosat", "smallsat",
        "gnss", "gps", "navigation", "positioning", "orbit", "astrodynamics",
        "propulsion", "rocket", "launch", "space", "antenna", "rf ", "microwave",
        "radar", "remote sensing", "telemetry", "attitude", "control system",
        "guidance", "avionics", "electronics", "semiconductor", "microelectr",
        "radiation", "optics", "photonics", "laser", "lidar", "sensor", "detector",
        "instrument", "imaging", "wireless", "communication", "signal processing",
        "geodesy", "geodetic", "geospatial", "earth observation", "plasma",
        "magnetospher", "ionospher", "solar", "atmospher", "space weather",
        "embedded", "fpga", "thermal", "structural", "composite", "mechanical",
        "radio", "terahertz", "spectrometr", "telemetry", "astro", "planetary",
    ),
}


cli_calls = 0


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower().replace("ø", "o").replace("æ", "ae").replace("ß", "ss").replace("đ", "d")
    s = re.sub(r"[^a-z\s\-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def name_tokens(s: str) -> list[str]:
    cleaned = re.sub(r"\([^)]*\)", " ", s or "")
    return [t for t in norm_text(cleaned).replace("-", " ").split() if t]


def strip_oa_id(val: str | None) -> str | None:
    if not val:
        return None
    val = str(val).strip()
    return val.rsplit("/", 1)[-1] if "/" in val else val


def run_oa(args: list[str]) -> dict:
    global cli_calls
    cli_calls += 1
    cmd = ["uv", "run", str(OPENALEX_CLI), *args]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "").strip()
        if "429" in err and ("budget" in err.lower() or "exhausted" in err.lower() or "rate limit" in err.lower()):
            print(f"\n[STOP] OpenAlex rate limit / budget reached:\n{err[:600]}", file=sys.stderr)
            raise SystemExit(42)
        print(f"[WARN] OpenAlex CLI failed ({' '.join(args[:4])}): {err[:300]}", file=sys.stderr)
        return {}
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as e:
        print(f"[WARN] Bad JSON from OpenAlex CLI: {e}", file=sys.stderr)
        return {}


def root_inst_name(inst_name: str) -> str:
    base = re.split(r"\s+[—–]\s+", inst_name.strip(), maxsplit=1)[0].strip()
    base = re.sub(r"\s*\([A-Za-z0-9\-/\s]{2,16}\)\s*$", "", base).strip()
    return INST_ALIASES.get(base, base)


def resolve_institution(iso: str, root_name: str, cache: dict) -> dict | None:
    key = f"{iso}|{root_name}"
    if key in cache:
        return cache[key]
    data = run_oa(["resolve", "institutions", root_name, "--per-page", "5"])
    results = data if isinstance(data, list) else (data.get("results") or [])
    rn = norm_text(root_name)

    chosen = None
    # Prefer exact display_name match (highest hint/works_count if int)
    exacts = [c for c in results if norm_text(c.get("display_name") or "") == rn]
    if exacts:
        exacts.sort(key=lambda c: c.get("hint") if isinstance(c.get("hint"), int) else 0, reverse=True)
        chosen = exacts[0]
    if not chosen:
        # Substring match with country hint check (if hint is str) or highest works_count
        iso2 = ISO3_TO_ISO2.get(iso, "")
        cname = ISO3_TO_NAME.get(iso, "").lower()
        for cand in results:
            hint_s = str(cand.get("hint") or "")
            dn = norm_text(cand.get("display_name") or "")
            if (iso2 and re.search(rf"\b{re.escape(iso2)}\b", hint_s)) or (cname and cname in hint_s.lower()):
                if rn in dn or dn in rn:
                    chosen = cand
                    break
        if not chosen:
            partials = [c for c in results if rn in norm_text(c.get("display_name") or "") or norm_text(c.get("display_name") or "") in rn]
            if partials:
                chosen = partials[0]
        if not chosen and results:
            chosen = results[0]

    val = None
    if chosen and chosen.get("id"):
        val = {
            "id": strip_oa_id(chosen["id"]),
            "name": chosen.get("display_name") or root_name,
            "hint": chosen.get("hint") if chosen.get("hint") is not None else "",
        }
    cache[key] = val
    return val


def classify_field(field: str, topics: list[dict]) -> str:
    if not topics:
        return "verified"  # No topic signal yet — do not flag false mismatch
    kws = FIELD_KEYWORDS.get(field, ())
    if not kws:
        return "verified"
    blob_parts = []
    for t in topics[:6]:
        blob_parts.append(t.get("display_name") or "")
        for lvl in ("subfield", "field", "domain"):
            obj = t.get(lvl)
            if isinstance(obj, dict) and obj.get("display_name"):
                blob_parts.append(obj["display_name"])
    blob = " " + norm_text(" ".join(blob_parts)) + " "
    return "verified" if any(kw in blob for kw in kws) else "other_field"


def match_author(person_name: str, candidates: list[dict]) -> dict | None:
    ptoks = name_tokens(person_name)
    if len(ptoks) < 2:
        return None
    p_full = " ".join(ptoks)
    p_first_init = ptoks[0][0]
    p_last = ptoks[-1]
    p_fl = f"{ptoks[0]} {p_last}"

    exact = []
    fl_match = []
    init_match = []

    for a in candidates:
        names = [a.get("display_name") or ""] + list(a.get("display_name_alternatives") or [])
        matched_exact = False
        matched_fl = False
        matched_init = False
        for nm in names:
            ntoks = name_tokens(nm)
            if len(ntoks) < 2:
                continue
            n_full = " ".join(ntoks)
            n_last = ntoks[-1]
            n_fl = f"{ntoks[0]} {n_last}"
            if n_full == p_full:
                matched_exact = True
                break
            if n_fl == p_fl:
                matched_fl = True
            elif n_last == p_last and ntoks[0][0] == p_first_init:
                matched_init = True
        if matched_exact:
            exact.append(a)
        elif matched_fl:
            fl_match.append(a)
        elif matched_init:
            init_match.append(a)

    if len(exact) == 1:
        return exact[0]
    if len(exact) > 1:
        # Pick highest works_count only if clearly dominant (>=5x runner-up), else skip ambiguous
        exact.sort(key=lambda x: x.get("works_count") or 0, reverse=True)
        if (exact[0].get("works_count") or 0) >= max(5, 5 * (exact[1].get("works_count") or 0)):
            return exact[0]
        return None
    if len(fl_match) == 1:
        return fl_match[0]
    if len(fl_match) > 1:
        fl_match.sort(key=lambda x: x.get("works_count") or 0, reverse=True)
        if (fl_match[0].get("works_count") or 0) >= max(5, 5 * (fl_match[1].get("works_count") or 0)):
            return fl_match[0]
        return None
    if len(fl_match) == 0 and len(init_match) == 1:
        return init_match[0]
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Enrich Atlas researchers via OpenAlex CLI.")
    parser.add_argument("--countries", required=True, help="Comma-separated ISO-3 codes (e.g. FIN,CHE)")
    parser.add_argument("--fields", default="astro,earth,rs,sat", help="Comma-separated fields")
    parser.add_argument("--batch-size", type=int, default=30, help="Unique last names per filter query")
    parser.add_argument("--max-pages", type=int, default=3, help="Max pages (100/page) per batch")
    args = parser.parse_args()

    countries = [c.strip().upper() for c in args.countries.split(",") if c.strip()]
    fields = [f.strip().lower() for f in args.fields.split(",") if f.strip()]

    inst_cache = json.loads(INST_CACHE_PATH.read_text("utf-8")) if INST_CACHE_PATH.exists() else {}
    enrich = json.loads(ENRICH_PATH.read_text("utf-8")) if ENRICH_PATH.exists() else {}

    # Collect entries grouped by (iso, oa_inst_id)
    records = []
    by_oa_inst: dict[tuple[str, str], list[dict]] = defaultdict(list)
    unresolved_insts = set()

    for iso in countries:
        for fld in fields:
            path = DATA_FIELDS_DIR / fld / f"{iso}.json"
            if not path.exists():
                continue
            data = json.loads(path.read_text("utf-8"))
            for city in data.get("cities", []):
                for inst in city.get("institutions", []):
                    inst_name = inst["name"]
                    root = root_inst_name(inst_name)
                    oa_inst = resolve_institution(iso, root, inst_cache)
                    if not oa_inst or not oa_inst.get("id"):
                        unresolved_insts.add((iso, root))
                        continue
                    oa_id = oa_inst["id"]
                    for u in inst.get("units", []):
                        r = u.get("researchers") or {}
                        for p in list(r.get("people") or []) + list(r.get("external") or []):
                            pname = (p.get("name") or "").strip()
                            if not pname:
                                continue
                            ekey = f"{fld}|{iso}|{inst_name}|{pname}"
                            rec = {
                                "key": ekey,
                                "field": fld,
                                "iso": iso,
                                "inst": inst_name,
                                "root": root,
                                "name": pname,
                                "role": p.get("k") or "unknown",
                                "oa_inst": oa_id,
                            }
                            records.append(rec)
                            by_oa_inst[(iso, oa_id)].append(rec)

    INST_CACHE_PATH.write_text(json.dumps(inst_cache, ensure_ascii=False, indent=2) + "\n", "utf-8")

    # Fetch authors per institution in batches of block_key ("<first_initial> <last_name>")
    for (iso, oa_id), recs in sorted(by_oa_inst.items()):
        todo = [r for r in recs if r["key"] not in enrich]
        if not todo:
            continue
        bk_map: dict[str, list[dict]] = defaultdict(list)
        for r in todo:
            toks = name_tokens(r["name"])
            if len(toks) >= 2 and len(toks[-1]) >= 2:
                bk = f"{toks[0][0]} {toks[-1]}"
                bk_map[bk].append(r)

        bks = sorted(bk_map.keys())
        inst_cands_count = 0
        for i in range(0, len(bks), args.batch_size):
            batch_bks = bks[i : i + args.batch_size]
            filt = f"affiliations.institution.id:{oa_id},block_key:{'|'.join(batch_bks)}"
            candidates = []
            for page in range(1, args.max_pages + 1):
                resp = run_oa([
                    "filter", "authors",
                    "--filter", filt,
                    "--select", "id,display_name,display_name_alternatives,orcid,works_count,cited_by_count,topics",
                    "--per-page", "100",
                    "--page", str(page),
                ])
                res = resp.get("results") or []
                candidates.extend(res)
                meta_count = (resp.get("meta") or {}).get("count") or 0
                if len(res) < 100 or page * 100 >= meta_count:
                    break
            inst_cands_count += len(candidates)

            for bk in batch_bks:
                for r in bk_map[bk]:
                    cand = match_author(r["name"], candidates)
                    if not cand:
                        enrich[r["key"]] = None
                        continue
                    raw_topics = cand.get("topics") or []
                    topics = [t.get("display_name") for t in raw_topics[:3] if t.get("display_name")]
                    subfields = []
                    for t in raw_topics[:5]:
                        sf = (t.get("subfield") or {}).get("display_name")
                        if sf and sf not in subfields:
                            subfields.append(sf)
                        if len(subfields) >= 2:
                            break
                    entry = {
                        "oa": strip_oa_id(cand.get("id")),
                        "works": cand.get("works_count") or 0,
                        "cites": cand.get("cited_by_count") or 0,
                        "topics": topics,
                        "subfields": subfields,
                        "match": classify_field(r["field"], raw_topics),
                    }
                    orcid = strip_oa_id(cand.get("orcid"))
                    if orcid:
                        entry["orcid"] = orcid
                    enrich[r["key"]] = entry

        print(f"  [{iso} {oa_id}] todo={len(todo)} unique_bk={len(bks)} fetched_candidates={inst_cands_count}")

    ENRICH_PATH.write_text(json.dumps(enrich, ensure_ascii=False, indent=2) + "\n", "utf-8")

    # Summary for requested countries/fields
    total = len(records)
    matched = 0
    verified = 0
    other_field = 0
    with_orcid = 0
    with_topics = 0
    by_field = defaultdict(lambda: [0, 0, 0, 0])  # total, matched, verified, other_field
    other_samples = []

    for r in records:
        bf = by_field[r["field"]]
        bf[0] += 1
        e = enrich.get(r["key"])
        if e:
            matched += 1
            bf[1] += 1
            if e.get("orcid"):
                with_orcid += 1
            if e.get("topics"):
                with_topics += 1
            if e.get("match") == "other_field":
                other_field += 1
                bf[3] += 1
                if len(other_samples) < 12:
                    other_samples.append((r["field"], r["iso"], r["name"], r["role"], e.get("topics", [])))
            else:
                verified += 1
                bf[2] += 1

    print(f"\n=== OpenAlex Summary ({','.join(countries)}) ===")
    print(f"OpenAlex CLI calls used: {cli_calls}")
    print(f"Unresolved institutions: {len(unresolved_insts)} -> {sorted(unresolved_insts)}")
    pct = (100.0 * matched / total) if total else 0.0
    print(f"Total records: {total} | Matched: {matched} ({pct:.1f}%) | Verified: {verified} | Other field: {other_field} | ORCID: {with_orcid} | With topics: {with_topics}")
    for fld in fields:
        t_cnt, m_cnt, v_cnt, o_cnt = by_field[fld]
        fp = (100.0 * m_cnt / t_cnt) if t_cnt else 0.0
        print(f"  {fld:5s}: total={t_cnt:4d}, matched={m_cnt:4d} ({fp:4.1f}%), verified={v_cnt:4d}, other_field={o_cnt:3d}")
    if other_samples:
        print("\nSample 'other_field' flags:")
        for fld, iso, nm, role, tps in other_samples:
            print(f"  [{fld}/{iso}] {nm} ({role}) -> {', '.join(tps[:3])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
