"""Classify France (FRA) Atlas researchers whose role is currently `unknown` via the theses.fr v1 API.

Reads `atlas/data/fields/{astro,rs,sat}/FRA.json`, queries
`https://theses.fr/api/v1/personnes/recherche/`, filters exact normalized full-name
matches for domain relevance (physics/astronomy/space/earth/RS/engineering/CS/math),
aggregates roles across split IdRef / ongoing-thesis entries, and writes a JSON audit
file with deterministic role labels aligned with `tools/roles.cjs`.

Usage:
  python tools/classify_fra_theses.py [--out <path>] [--apply]
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

SOURCE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ATLAS_DATA_DIR = os.path.abspath(os.path.join(SOURCE_DIR, "..", "data", "fields"))
DEFAULT_OUT = (
    r"C:\Users\HP\.gemini\antigravity\brain\df10dc4e-29ea-47da-962c-a9507a55ee77"
    r"\scratch\fra_theses_classification.json"
)

FIELD_TXT = {
    "astro": os.path.join(SOURCE_DIR, "fields", "astro", "countries", "FRA", "institutes.txt"),
    "rs": os.path.join(SOURCE_DIR, "fields", "rs", "countries", "FRA", "institutes.txt"),
    "sat": os.path.join(SOURCE_DIR, "fields", "sat", "countries", "FRA", "institutes.txt"),
}

DOMAIN_DISC_RE = re.compile(
    r"physiqu|astrophys|astronom|univers|cosmos|planet|terre|geophys|geolog|geomat|geosc|"
    r"teledetect|ocean|atmosph|climat|spatial|aero|optiqu|electron|signal|image|"
    r"informatiqu|math|mecaniqu|astrochim|geochim|physico-chim|environn|instrument|energi|nucleair|"
    r"particul|gravitation|laser|plasma|ingenieur|sciences de la matiere|"
    r"sciences et techn|materiau|acoustiqu|hydrolog|meteorolog|robotiqu|telecom|"
    r"automatiqu|traitement|astropartic|cosmolog|sciences de la terre|science de la terre|"
    r"genie electriq|systemes embarqu|micro et nanosystem",
    re.I,
)

SPECIALIZED_ETAB_RE = re.compile(
    r"observatoire|isae|supaero|onera|cnes|\bign\b|polytechnique|centrale|mines|"
    r"telecom|ens\b|ecole normale|institut d'optique|ipgp|espci",
    re.I,
)

YEAR_PREFIX_RE = re.compile(r"^(\d{4})[A-Z]")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.lower().replace("đ", "d")
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return s


def query_theses_api(query_str: str, timeout: float = 12.0) -> dict:
    url = (
        "https://theses.fr/api/v1/personnes/recherche/?q="
        + urllib.parse.quote(query_str)
        + "&nombre=10"
    )
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "SpaceVerseAtlas/1.0 (academic directory role verification)",
            "Accept": "application/json",
        },
    )
    last_err = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt == 0:
                time.sleep(1.5)
                continue
            raise
        except Exception as exc:
            last_err = exc
            if attempt == 0:
                time.sleep(0.8)
                continue
            raise
    raise last_err


def is_domain_relevant(hit: dict) -> bool:
    discs = hit.get("disciplines") or []
    etabs = hit.get("etablissements") or []
    if discs:
        joined = " | ".join(norm(d) for d in discs if isinstance(d, str))
        if DOMAIN_DISC_RE.search(joined):
            return True
        return False
    # Only allow missing disciplines if institution itself is a specialized STEM/space school.
    joined_e = " | ".join(norm(e) for e in etabs if isinstance(e, str))
    return bool(SPECIALIZED_ETAB_RE.search(joined_e))


def classify_person(name: str) -> dict:
    target_n = norm(name)
    # Try exact quoted search first, fall back to unquoted if zero hits.
    used_q = f'"{name}"'
    res = query_theses_api(used_q)
    hits = res.get("personnes") or []
    exact = [
        h
        for h in hits
        if norm(f"{h.get('prenom', '')} {h.get('nom', '')}") == target_n
    ]
    if not exact:
        used_q = name
        res = query_theses_api(used_q)
        hits = res.get("personnes") or []
        exact = [
            h
            for h in hits
            if norm(f"{h.get('prenom', '')} {h.get('nom', '')}") == target_n
        ]

    domain_hits = [h for h in exact if is_domain_relevant(h)]
    if not domain_hits:
        return {
            "name": name,
            "query": used_q,
            "status": "unmatched" if not exact else "non_domain_only",
            "new_role": None,
            "new_k": "unknown",
            "roles_agg": {},
            "theses_sample": [],
            "disciplines": sorted(
                {d for h in exact for d in (h.get("disciplines") or []) if isinstance(d, str)}
            )[:4],
            "etablissements": sorted(
                {e for h in exact for e in (h.get("etablissements") or []) if isinstance(e, str)}
            )[:4],
        }

    roles_agg: Counter = Counter()
    all_theses: set[str] = set()
    all_discs: set[str] = set()
    all_etabs: set[str] = set()
    for h in domain_hits:
        for rk, rv in (h.get("roles") or {}).items():
            try:
                roles_agg[rk] += int(rv)
            except (TypeError, ValueError):
                pass
        for tid in h.get("theses") or []:
            if isinstance(tid, str) and tid:
                all_theses.add(tid)
        for d in h.get("disciplines") or []:
            if isinstance(d, str) and d:
                all_discs.add(d)
        for e in h.get("etablissements") or []:
            if isinstance(e, str) and e:
                all_etabs.add(e)

    defended_years = sorted(
        {int(m.group(1)) for tid in all_theses if (m := YEAR_PREFIX_RE.match(tid))}
    )
    has_ongoing = any(tid.startswith("s") for tid in all_theses)

    dir_cnt = roles_agg.get("Directeur / Directrice", 0)
    jury_cnt = (
        roles_agg.get("Rapporteur / Rapporteuse", 0)
        + roles_agg.get("Président / Présidente du jury", 0)
        + roles_agg.get("Examinateur / Examinatrice", 0)
    )
    auth_cnt = roles_agg.get("Auteur / Autrice", 0)

    if dir_cnt >= 1:
        new_role = "Directeur de thèse (theses.fr)"
        new_k = "staff"
    elif jury_cnt >= 1:
        if defended_years:
            new_role = f"Nghiên cứu viên (tiến sĩ {defended_years[0]}; hội đồng luận án, theses.fr)"
        else:
            new_role = "Nghiên cứu viên (hội đồng luận án, theses.fr)"
        new_k = "researcher"
    elif auth_cnt >= 1:
        if has_ongoing and not defended_years:
            new_role = "Nghiên cứu sinh (theses.fr)"
            new_k = "student"
        elif defended_years and defended_years[-1] >= 2022:
            new_role = f"Nghiên cứu sau tiến sĩ (tiến sĩ {defended_years[-1]}, theses.fr)"
            new_k = "postdoc"
        elif defended_years:
            new_role = f"Nghiên cứu viên (tiến sĩ {defended_years[-1]}, theses.fr)"
            new_k = "researcher"
        else:
            new_role = "Nghiên cứu viên (theses.fr)"
            new_k = "researcher"
    else:
        return {
            "name": name,
            "query": used_q,
            "status": "no_usable_role",
            "new_role": None,
            "new_k": "unknown",
            "roles_agg": dict(roles_agg),
            "theses_sample": sorted(all_theses)[:6],
            "disciplines": sorted(all_discs)[:4],
            "etablissements": sorted(all_etabs)[:4],
        }

    return {
        "name": name,
        "query": used_q,
        "status": "classified",
        "new_role": new_role,
        "new_k": new_k,
        "roles_agg": dict(roles_agg),
        "defended_years": defended_years,
        "has_ongoing": has_ongoing,
        "theses_sample": sorted(all_theses)[:6],
        "disciplines": sorted(all_discs)[:4],
        "etablissements": sorted(all_etabs)[:4],
    }


def collect_fra_unknowns() -> list[dict]:
    records = []
    for fld in ("astro", "rs", "sat"):
        p = os.path.join(ATLAS_DATA_DIR, fld, "FRA.json")
        if not os.path.exists(p):
            continue
        obj = json.load(open(p, encoding="utf-8"))
        for ci in obj.get("cities", []):
            for inst in ci.get("institutions", []):
                for u in inst.get("units", []):
                    r = u.get("researchers", {})
                    for sec in ("people", "external"):
                        for x in r.get(sec, []):
                            if x.get("k") == "unknown" and x.get("name"):
                                records.append(
                                    {
                                        "field": fld,
                                        "inst": inst["name"],
                                        "unit": u["name"],
                                        "section": sec,
                                        "name": x["name"],
                                        "old_role": x.get("role", ""),
                                        "url": x.get("url", ""),
                                    }
                                )
    return records


def apply_to_dsl(records: list[dict], results_by_norm: dict[str, dict]) -> dict[str, int]:
    # Build lookup: (field, inst_name, unit_name, norm_person_name) -> (new_role, old_role)
    targets_by_field: dict[str, dict[tuple[str, str, str], dict]] = defaultdict(dict)
    for rec in records:
        res = results_by_norm.get(norm(rec["name"]))
        if not res or res["status"] != "classified" or not res["new_role"]:
            continue
        key = (rec["inst"], rec["unit"], norm(rec["name"]))
        targets_by_field[rec["field"]][key] = res

    stats = {}
    for fld, txt_path in FIELD_TXT.items():
        targets = targets_by_field.get(fld)
        if not targets or not os.path.exists(txt_path):
            stats[fld] = 0
            continue
        lines = open(txt_path, encoding="utf-8").read().splitlines(keepends=True)
        out_lines = []
        cur_inst = ""
        cur_unit = ""
        unit_src = ""
        unit_url = ""
        changed = 0
        for raw in lines:
            nl = "\r\n" if raw.endswith("\r\n") else ("\n" if raw.endswith("\n") else "")
            line = raw.rstrip("\r\n")
            stripped = line.strip()
            if stripped.startswith("@inst "):
                cur_inst = stripped[6:].strip()
                cur_unit = ""
                unit_src = ""
                unit_url = ""
                out_lines.append(raw)
                continue
            if stripped.startswith("#unit "):
                cur_unit = stripped[6:].strip()
                unit_src = ""
                unit_url = ""
                out_lines.append(raw)
                continue
            if cur_unit and not stripped.startswith(("p:", "pp:", "x:", "xx:")):
                k, _, v = stripped.partition(":")
                if k.strip() == "src":
                    unit_src = v.strip().split(" ; ")[0].strip()
                elif k.strip() == "url":
                    unit_url = v.strip()
                out_lines.append(raw)
                continue
            if stripped.startswith(("p:", "x:")):
                prefix = stripped[:2]
                body = stripped[2:].strip()
                parts = [s.strip() for s in body.split("|")]
                nm = parts[0]
                tkey = (cur_inst, cur_unit, norm(nm))
                if tkey in targets:
                    new_role = targets[tkey]["new_role"]
                    url_part = parts[2] if len(parts) > 2 else ""
                    if url_part:
                        out_lines.append(f"{prefix} {nm} | {new_role} | {url_part}{nl}")
                    else:
                        out_lines.append(f"{prefix} {nm} | {new_role}{nl}")
                    changed += 1
                    continue
            if stripped.startswith(("pp:", "xx:")):
                prefix = stripped[:3]
                p_single = "p:" if prefix == "pp:" else "x:"
                body = stripped[3:].strip()
                old_role, _, ns_raw = body.partition("|")
                names = [s.strip() for s in ns_raw.split(";") if s.strip()]
                keep_names = []
                extracted = []
                fallback_url = unit_src or unit_url
                for nm in names:
                    tkey = (cur_inst, cur_unit, norm(nm))
                    if tkey in targets:
                        extracted.append((nm, targets[tkey]["new_role"]))
                        changed += 1
                    else:
                        keep_names.append(nm)
                if extracted:
                    if keep_names:
                        out_lines.append(f"{prefix} {old_role.strip()} | {'; '.join(keep_names)}{nl}")
                    for nm, new_role in extracted:
                        if fallback_url:
                            out_lines.append(f"{p_single} {nm} | {new_role} | {fallback_url}{nl}")
                        else:
                            out_lines.append(f"{p_single} {nm} | {new_role}{nl}")
                    continue
            out_lines.append(raw)
        with open(txt_path, "w", encoding="utf-8", newline="") as fh:
            fh.writelines(out_lines)
        stats[fld] = changed
    return stats


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=DEFAULT_OUT)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--cached", action="store_true", help="Reuse --out JSON results without re-querying API")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()

    records = collect_fra_unknowns()
    unique_names = sorted({r["name"] for r in records})
    print(f"Collected {len(records)} FRA unknown records ({len(unique_names)} unique names).")

    if args.cached and os.path.exists(args.out):
        data = json.load(open(args.out, encoding="utf-8"))
        results_by_norm = {norm(r["name"]): r for r in data["person_results"]}
        print(f"Loaded {len(results_by_norm)} cached theses.fr results from {args.out}")
    else:
        results_by_norm: dict[str, dict] = {}
        errors: list[tuple[str, str]] = []
        t0 = time.time()
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futs = {pool.submit(classify_person, nm): nm for nm in unique_names}
            done = 0
            for fut in as_completed(futs):
                nm = futs[fut]
                done += 1
                try:
                    res = fut.result()
                    results_by_norm[norm(nm)] = res
                except Exception as exc:
                    errors.append((nm, str(exc)))
                if done % 50 == 0 or done == len(unique_names):
                    print(f"  Progress: {done}/{len(unique_names)} ({time.time()-t0:.1f}s), errors={len(errors)}")

        status_cnt = Counter(r["status"] for r in results_by_norm.values())
        k_cnt = Counter(r["new_k"] for r in results_by_norm.values())
        rec_k_cnt = Counter(
            results_by_norm.get(norm(rec["name"]), {}).get("new_k", "unknown")
            for rec in records
        )
        os.makedirs(os.path.dirname(args.out), exist_ok=True)
        payload = {
            "total_records": len(records),
            "unique_names": len(unique_names),
            "errors": errors,
            "unique_status_counts": dict(status_cnt),
            "unique_new_k_counts": dict(k_cnt),
            "record_new_k_counts": dict(rec_k_cnt),
            "person_results": sorted(results_by_norm.values(), key=lambda x: x["name"]),
        }
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
        print(f"Saved results to {args.out}")
        print(f"Unique status counts: {dict(status_cnt)}")
        print(f"Unique new_k counts:  {dict(k_cnt)}")
        print(f"Record new_k counts:  {dict(rec_k_cnt)}")
        print(f"API errors: {len(errors)}")
        if errors:
            for nm, err in errors[:10]:
                print(f"  ERR {nm}: {err}")

    if args.apply:
        applied = apply_to_dsl(records, results_by_norm)
        print(f"Applied updates to DSL files: {applied} (total={sum(applied.values())})")


if __name__ == "__main__":
    main()
