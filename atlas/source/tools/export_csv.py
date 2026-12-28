"""Export the compiled Space-Verse Atlas database to organized, Excel-ready CSV files.

Reads directly from F:\\spaceweb\\mainweb\\atlas\\data\\ (and countries.geojson for region/country names).
Outputs UTF-8 with BOM (utf-8-sig) RFC 4180 CSVs into F:\\spaceweb\\mainweb\\atlas\\exports\\:
  - researchers_all.csv
  - by_field/researchers_{astro,earth,rs,sat}.csv
  - institutions_summary.csv
  - countries_summary.csv
  - masters_programmes.csv

Usage:
  python tools/export_csv.py
"""

from __future__ import annotations

import csv
import json
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path

ATLAS_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ATLAS_DIR / "data"
FIELDS_DIR = DATA_DIR / "fields"
GEOJSON_PATH = ATLAS_DIR / "source" / "countries.geojson"
OUT_DIR = ATLAS_DIR / "exports"
BY_FIELD_DIR = OUT_DIR / "by_field"

FIELDS = ("astro", "earth", "rs", "sat")
ROLES = ("staff", "researcher", "postdoc", "student", "emeritus", "guest", "tech", "unknown")
EU_EXTRA = {"ARM", "AZE", "CYP", "CYN", "GEO", "TUR"}
NA_ONLY = {"CAN", "USA", "MEX", "GRL"}


def region_of(props: dict) -> str:
    code = props.get("ADM0_A3", "")
    cont = props.get("CONTINENT", "")
    sub = props.get("SUBREGION", "")
    if cont == "Europe" or code in EU_EXTRA:
        return "eu"
    if code in NA_ONLY:
        return "na"
    if cont == "South America" or (cont == "North America" and sub in ("Caribbean", "Central America")):
        return "latam"
    if cont == "Africa" or (sub == "Western Asia" and code not in EU_EXTRA) or code == "IRN":
        return "mena_af"
    if cont in ("Oceania", "Asia"):
        return "apac"
    return "other"


def is_root_url(url: str) -> bool:
    if not url:
        return False
    try:
        parsed = urllib.parse.urlparse(url.strip())
        return parsed.scheme in ("http", "https") and parsed.path.rstrip("/") == ""
    except ValueError:
        return False


def load_country_meta() -> dict[str, dict]:
    geo = json.loads(GEOJSON_PATH.read_text(encoding="utf-8"))
    meta: dict[str, dict] = {}
    for feat in geo.get("features", []):
        props = feat.get("properties", {})
        code = props.get("ADM0_A3")
        if not code:
            continue
        meta[code] = {
            "region": region_of(props),
            "name_en": props.get("NAME_EN") or props.get("NAME") or code,
            "name_vi": props.get("NAME_VI") or props.get("NAME_EN") or code,
        }
    return meta


def flatten_value(val) -> str:
    if val is None:
        return ""
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, str):
        return val
    if isinstance(val, list):
        parts = []
        for item in val:
            if isinstance(item, dict):
                # Readable formatting for scholarships / sites dicts
                if "name" in item and "amount" in item:
                    bits = [str(item.get("name", "")).strip()]
                    if item.get("amount"):
                        bits.append(f"({item['amount']})")
                    if item.get("url"):
                        bits.append(f"[{item['url']}]")
                    parts.append(" ".join(bits))
                elif "institution" in item and "country" in item:
                    loc = ", ".join(x for x in (item.get("city", ""), item.get("country", "")) if x)
                    role = f" [{item['role']}]" if item.get("role") else ""
                    parts.append(f"{item['institution']} ({loc}){role}")
                else:
                    parts.append(json.dumps(item, ensure_ascii=False))
            else:
                parts.append(str(item))
        return "; ".join(parts)
    return json.dumps(val, ensure_ascii=False)


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main() -> None:
    country_meta = load_country_meta()
    i18n_en = json.loads((DATA_DIR / "i18n-en.json").read_text(encoding="utf-8"))

    researcher_cols = [
        "field", "region", "country_iso", "country_name", "city", "state", "lon", "lat",
        "institution", "institution_type", "institution_kind", "institution_url",
        "unit", "unit_kind", "unit_url",
        "name", "role_category", "role_vi", "role_en",
        "person_url", "is_personal_profile", "is_root_url",
        "source_url", "checked",
    ]
    inst_cols = [
        "field", "region", "country_iso", "country_name", "city", "state", "lon", "lat",
        "institution", "institution_type", "institution_kind", "coverage",
        "institution_url", "structure_url", "units_count",
        "total_people", *ROLES, "personal_profiles", "root_urls", "research_focus",
    ]
    country_cols = [
        "field", "region", "country_iso", "country_name",
        "cities_count", "institutions_count",
        "total_people", *ROLES, "personal_profiles", "profile_pct", "root_url_pct",
    ]

    all_rows: list[dict] = []
    by_field_rows: dict[str, list[dict]] = {fld: [] for fld in FIELDS}
    inst_rows: list[dict] = []
    country_rows: list[dict] = []

    for fld in FIELDS:
        fld_dir = FIELDS_DIR / fld
        for json_path in sorted(fld_dir.glob("*.json")):
            iso = json_path.stem
            data = json.loads(json_path.read_text(encoding="utf-8"))
            cm = country_meta.get(iso, {"region": "other", "name_en": iso})
            region = cm["region"]
            country_name = cm["name_en"]

            c_cities: set[str] = set()
            c_inst_count = 0
            c_roles = Counter()
            c_total = 0
            c_prof = 0
            c_root = 0

            for city_obj in data.get("cities", []):
                state_code = city_obj.get("stateCode", "")
                coords = city_obj.get("coordinates") or []
                is_zero_coord = len(coords) == 2 and coords[0] == 0 and coords[1] == 0
                base_lon = "" if (len(coords) != 2 or is_zero_coord) else coords[0]
                base_lat = "" if (len(coords) != 2 or is_zero_coord) else coords[1]
                city_fallback = city_obj.get("city", "")

                for inst in city_obj.get("institutions", []):
                    city_label = inst.get("cityLabel") or city_fallback
                    c_cities.add(city_label)
                    c_inst_count += 1

                    i_roles = Counter()
                    i_total = 0
                    i_prof = 0
                    i_root = 0
                    units = inst.get("units", [])

                    for unit in units:
                        u_name = unit.get("name", "")
                        u_kind = unit.get("kind", "")
                        u_url = unit.get("url", "")
                        res = unit.get("researchers") or {}
                        sources = res.get("sources") or []
                        src_url = "; ".join(sources)
                        checked = res.get("checked", "")

                        members = list(res.get("people") or []) + list(res.get("external") or [])
                        for p in members:
                            p_role_vi = p.get("role", "")
                            p_role_en = i18n_en.get(p_role_vi, "")
                            p_k = p.get("k") or "unknown"
                            if p_k not in ROLES:
                                p_k = "unknown"
                            p_url = p.get("url", "")
                            is_prof = bool(p.get("profile"))
                            is_root = is_root_url(p_url)

                            row = {
                                "field": fld,
                                "region": region,
                                "country_iso": iso,
                                "country_name": country_name,
                                "city": city_label,
                                "state": state_code,
                                "lon": base_lon,
                                "lat": base_lat,
                                "institution": inst.get("name", ""),
                                "institution_type": inst.get("type", ""),
                                "institution_kind": inst.get("instKind", ""),
                                "institution_url": inst.get("url", ""),
                                "unit": u_name,
                                "unit_kind": u_kind,
                                "unit_url": u_url,
                                "name": p.get("name", ""),
                                "role_category": p_k,
                                "role_vi": p_role_vi,
                                "role_en": p_role_en,
                                "person_url": p_url,
                                "is_personal_profile": "true" if is_prof else "false",
                                "is_root_url": "true" if is_root else "false",
                                "source_url": src_url,
                                "checked": checked,
                            }
                            all_rows.append(row)
                            by_field_rows[fld].append(row)

                            i_roles[p_k] += 1
                            i_total += 1
                            if is_prof:
                                i_prof += 1
                            if is_root:
                                i_root += 1

                    c_roles.update(i_roles)
                    c_total += i_total
                    c_prof += i_prof
                    c_root += i_root

                    inst_rows.append({
                        "field": fld,
                        "region": region,
                        "country_iso": iso,
                        "country_name": country_name,
                        "city": city_label,
                        "state": state_code,
                        "lon": base_lon,
                        "lat": base_lat,
                        "institution": inst.get("name", ""),
                        "institution_type": inst.get("type", ""),
                        "institution_kind": inst.get("instKind", ""),
                        "coverage": inst.get("coverage", ""),
                        "institution_url": inst.get("url", ""),
                        "structure_url": inst.get("structureUrl", ""),
                        "units_count": len(units),
                        "total_people": i_total,
                        **{r: i_roles.get(r, 0) for r in ROLES},
                        "personal_profiles": i_prof,
                        "root_urls": i_root,
                        "research_focus": inst.get("research", ""),
                    })

            country_rows.append({
                "field": fld,
                "region": region,
                "country_iso": iso,
                "country_name": country_name,
                "cities_count": len(c_cities),
                "institutions_count": c_inst_count,
                "total_people": c_total,
                **{r: c_roles.get(r, 0) for r in ROLES},
                "personal_profiles": c_prof,
                "profile_pct": f"{(100.0 * c_prof / c_total):.1f}" if c_total else "0.0",
                "root_url_pct": f"{(100.0 * c_root / c_total):.1f}" if c_total else "0.0",
            })

    # Deterministic sorting
    res_sort = lambda r: (r["field"], r["region"], r["country_iso"], r["city"].lower(), r["institution"].lower(), r["unit"].lower(), r["role_category"], r["name"].lower())
    all_rows.sort(key=res_sort)
    for fld in FIELDS:
        by_field_rows[fld].sort(key=res_sort)
    inst_rows.sort(key=lambda r: (r["field"], r["region"], r["country_iso"], -r["total_people"], r["institution"].lower()))
    country_rows.sort(key=lambda r: (r["field"], r["region"], -r["total_people"], r["country_iso"]))

    # Master's programmes
    prog_data = json.loads((DATA_DIR / "programmes.json").read_text(encoding="utf-8"))
    pdict = prog_data.get("programmes", {})
    prog_keys = [
        "id", "name", "degree", "scope", "track", "fields", "countries", "institutions",
        "language", "duration", "tuition", "deadline", "status", "statusNote",
        "scholarships", "summary", "url", "sources", "origin",
    ]
    prog_rows: list[dict] = []
    for pid, item in sorted(pdict.items()):
        sites = item.get("sites") or []
        p_countries = sorted({s.get("country", "") for s in sites if s.get("country")})
        p_insts = list(dict.fromkeys(s.get("institution", "") for s in sites if s.get("institution")))
        row = {k: "" for k in prog_keys}
        for k in item:
            if k == "sites":
                continue
            if k not in prog_keys:
                prog_keys.append(k)
            row[k] = flatten_value(item[k])
        row["id"] = item.get("id", pid)
        row["countries"] = "; ".join(p_countries)
        row["institutions"] = "; ".join(p_insts)
        prog_rows.append(row)

    # Write all CSVs
    outputs: list[tuple[Path, int]] = []
    p_all = OUT_DIR / "researchers_all.csv"
    outputs.append((p_all, write_csv(p_all, researcher_cols, all_rows)))
    for fld in FIELDS:
        pf = BY_FIELD_DIR / f"researchers_{fld}.csv"
        outputs.append((pf, write_csv(pf, researcher_cols, by_field_rows[fld])))
    p_inst = OUT_DIR / "institutions_summary.csv"
    outputs.append((p_inst, write_csv(p_inst, inst_cols, inst_rows)))
    p_ctry = OUT_DIR / "countries_summary.csv"
    outputs.append((p_ctry, write_csv(p_ctry, country_cols, country_rows)))
    p_prog = OUT_DIR / "masters_programmes.csv"
    outputs.append((p_prog, write_csv(p_prog, prog_keys, prog_rows)))

    # Integrity verification: re-read every CSV with DictReader
    print("=== EXPORTED CSVs & INTEGRITY CHECK ===")
    for path, written in outputs:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []
            count = sum(1 for _ in reader)
        size_mb = path.stat().st_size / (1024 * 1024)
        assert headers and all(headers), f"Empty header in {path}"
        assert count == written, f"Row mismatch in {path}: wrote {written}, read {count}"
        print(f"  OK | {path.relative_to(ATLAS_DIR)!s:<42} | {count:>6} rows | {len(headers):>2} cols | {size_mb:6.2f} MB")

    sum_fields = sum(len(by_field_rows[f]) for f in FIELDS)
    sum_insts = sum(r["total_people"] for r in inst_rows)
    sum_ctry = sum(r["total_people"] for r in country_rows)
    assert len(all_rows) == sum_fields == sum_insts == sum_ctry, (
        f"Count mismatch: all={len(all_rows)}, by_field={sum_fields}, inst={sum_insts}, ctry={sum_ctry}"
    )
    role_counts = Counter(r["role_category"] for r in all_rows)
    print(f"\nVerified totals: {len(all_rows)} researcher rows across {len(inst_rows)} institutions & {len(country_rows)} field-country pairs; {len(prog_rows)} master's programmes.")
    print("Roles:", json.dumps(dict(role_counts)))


if __name__ == "__main__":
    main()
