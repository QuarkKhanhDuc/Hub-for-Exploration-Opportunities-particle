"""Batch probe official university/institute directory URLs and run DSL pre-flight checks.

Usage:
  python tools/probe_batch.py --input targets.json --out cache_dir [--workers 12] [--timeout 10]

Strict hygiene:
  - Uses default verified TLS (never disables certificate checks).
  - Never attempts to bypass 403/CAPTCHA/anti-bot gates.
  - Also exposes reusable helpers: clean_name(), is_excluded_role(), preflight_check_dsl().
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Iterable

USER_AGENT = "Mozilla/5.0 (compatible; SpaceVerseAtlasBot/1.0; +https://github.com/space-verse)"

TITLE_PREFIX_RE = re.compile(
    r"^(?:(?:Distinguished|Regents|University|Endowed|Emeritus|Full|Associate|Assistant|Adjunct|Visiting|Research|Teaching|Clinical|Senior|Junior)\s+)*"
    r"(?:Professor|Prof\.?|Dr\.?|Mr\.?|Ms\.?|Mrs\.?|Miss|Mx\.?)\s+",
    re.IGNORECASE,
)

EXCLUDED_ROLE_RE = re.compile(
    r"\b(?:emeritus|emerita|retired|former|deceased|in memoriam|visiting|guest|honorary|"
    r"adjunct|affiliate|courtesy|administrative|admin\s+staff|office\s+manager|"
    r"department\s+coordinator|executive\s+assistant|secretary|accountant|hr\s+manager|"
    r"technical\s+staff|lab\s+technician|it\s+support|webmaster)\b",
    re.IGNORECASE,
)

HEADER_NAME_RE = re.compile(
    r"^(?:name|full\s+name|faculty|staff|people|research\s+field|position|title|role|"
    r"professor\s+emeritus|directory|email|phone|office|profile|view\s+page)$",
    re.IGNORECASE,
)

BADGE_TOKEN_RE = re.compile(
    r"\b(?:Corresponding|Distinguished|Honorary|Emeritus|Adjunct)\b\s*",
    re.IGNORECASE,
)

PROFILE_LINK_RE = re.compile(
    r'href=["\']([^"\']*(?:/people/|/faculty/|/profile|/directory/|/person/|/member/|/staff/|/researchers/|/users/)[^"\']*)["\']',
    re.IGNORECASE,
)
MAILTO_RE = re.compile(r"mailto:[^\"'>\s]+", re.IGNORECASE)
EMERITUS_RE = re.compile(r"\b(?:emeritus|retired|former\s+faculty)\b", re.IGNORECASE)
LOWERCASE_START_RE = re.compile(r"^[a-z]")


def clean_name(raw: str) -> str:
    """Normalize a scraped person name without corrupting leading letters."""
    s = re.sub(r"<[^>]+>", " ", raw)
    s = re.sub(r"\s+", " ", s).strip(" \t\r\n,;|:-–—")
    # Remove known HTML title prefixes using strict word boundaries.
    for _ in range(3):
        nxt = TITLE_PREFIX_RE.sub("", s).strip(" \t\r\n,;|:-–—")
        if nxt == s:
            break
        s = nxt
    s = BADGE_TOKEN_RE.sub("", s)
    s = re.sub(r"\s+", " ", s).strip(" \t\r\n,;|:-–—")
    return s


def is_excluded_role(text: str) -> bool:
    """Return True if a role/heading/name string belongs to excluded categories."""
    if not text:
        return False
    return bool(EXCLUDED_ROLE_RE.search(text))


def is_root_url(url: str) -> bool:
    if not url:
        return True
    try:
        parsed = urllib.parse.urlparse(url.strip())
        return parsed.scheme in ("http", "https") and parsed.path.rstrip("/") == ""
    except ValueError:
        return True


def _fetch_url(url: str, timeout: int) -> tuple[int, str, str]:
    """Fetch a single URL with strict TLS verification. Returns (status, body, err)."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"})
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read()
            charset = resp.headers.get_content_charset() or "utf-8"
            body = raw.decode(charset, errors="replace")
            return resp.status, body, ""
    except urllib.error.HTTPError as e:
        return e.code, "", f"HTTP {e.code}"
    except urllib.error.URLError as e:
        return 0, "", f"URLError: {e.reason}"
    except Exception as e:  # noqa: BLE001
        return 0, "", f"{type(e).__name__}: {e}"


def probe_target(target: dict, out_dir: Path, timeout: int) -> dict:
    tid = target["id"]
    best_err = "no_urls"
    attempts = []
    for url in target.get("urls", []):
        status, body, err = _fetch_url(url, timeout)
        if status == 200 and len(body) >= 800:
            low = body.lower()
            if "<title>just a moment" in low or "captcha" in low and len(body) < 12000:
                attempts.append({"url": url, "status": status, "err": "anti_bot_challenge"})
                best_err = "anti_bot_challenge"
                continue
            out_file = out_dir / f"{tid}.html"
            out_file.write_text(body, encoding="utf-8")
            mailtos = len(set(m.lower() for m in MAILTO_RE.findall(body)))
            profs = len(set(PROFILE_LINK_RE.findall(body)))
            has_em = bool(EMERITUS_RE.search(body))
            return {
                "id": tid,
                "field": target.get("field", ""),
                "iso": target.get("iso", ""),
                "inst": target.get("inst", ""),
                "ok": True,
                "status": 200,
                "url": url,
                "bytes": len(body),
                "mailtos": mailtos,
                "profile_links": profs,
                "has_emeritus": has_em,
                "file": str(out_file),
                "err": "",
            }
        reason = err or f"stub_{len(body)}b"
        attempts.append({"url": url, "status": status, "err": reason})
        best_err = reason
    return {
        "id": tid,
        "field": target.get("field", ""),
        "iso": target.get("iso", ""),
        "inst": target.get("inst", ""),
        "ok": False,
        "status": attempts[-1]["status"] if attempts else 0,
        "url": attempts[0]["url"] if attempts else "",
        "bytes": 0,
        "mailtos": 0,
        "profile_links": 0,
        "has_emeritus": False,
        "file": "",
        "err": best_err,
        "attempts": attempts,
    }


def preflight_check_dsl(
    dsl_path: Path,
    geojson_path: Path | None = None,
    iso_code: str | None = None,
    only_insts: Iterable[str] | None = None,
) -> list[str]:
    """Validate an institutes.txt file before merge_country.cjs + build.cjs.

    Returns a list of error strings (empty list means clean).
    """
    errors: list[str] = []
    if geojson_path and iso_code:
        geo = json.loads(geojson_path.read_text(encoding="utf-8"))
        codes = {f["properties"].get("ADM0_A3") for f in geo.get("features", [])}
        if iso_code not in codes:
            errors.append(f"[GEOJSON] Missing ISO3 {iso_code} in {geojson_path}")

    only_set = set(only_insts) if only_insts else None
    cur_inst = ""
    in_scope = only_set is None
    seen_in_inst: set[str] = set()

    for lineno, raw in enumerate(dsl_path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if line.startswith("@inst "):
            cur_inst = line[6:].strip()
            in_scope = (only_set is None) or (cur_inst in only_set)
            seen_in_inst = set()
            continue
        if not in_scope:
            continue
        if line.startswith(("url:", "src:", "structureUrl:")):
            u = line.split(":", 1)[1].strip()
            if only_set is not None and is_root_url(u):
                errors.append(f"[ROOT_URL] {dsl_path.name}:{lineno} ({cur_inst}): {u}")
            continue
        if line.startswith("p:"):
            parts = [p.strip() for p in line[2:].split("|")]
            name = parts[0] if parts else ""
            role = parts[1] if len(parts) > 1 else ""
            if not name:
                errors.append(f"[EMPTY_NAME] {dsl_path.name}:{lineno} ({cur_inst})")
                continue
            if HEADER_NAME_RE.match(name):
                errors.append(f"[HEADER_NAME] {dsl_path.name}:{lineno} ({cur_inst}): {name!r}")
            if LOWERCASE_START_RE.match(name):
                errors.append(f"[LOWERCASE_NAME] {dsl_path.name}:{lineno} ({cur_inst}): {name!r}")
            if is_excluded_role(role) and not re.search(r"danh dự|emeritus|thỉnh giảng", role, re.I):
                # Only flag newly-scoped units for excluded role leaks.
                if only_set is not None:
                    errors.append(f"[EXCLUDED_ROLE] {dsl_path.name}:{lineno} ({cur_inst}): {name!r} | {role!r}")
            if only_set is not None:
                key = re.sub(r"\s+", " ", name.lower())
                if key in seen_in_inst:
                    errors.append(f"[DUP_NAME] {dsl_path.name}:{lineno} ({cur_inst}): {name!r}")
                seen_in_inst.add(key)
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Batch-probe official Atlas directory URLs.")
    ap.add_argument("--input", required=True, help="Path to targets JSON file.")
    ap.add_argument("--out", required=True, help="Output cache directory for HTML + summary.json.")
    ap.add_argument("--workers", type=int, default=12, help="Max concurrent HTTP workers.")
    ap.add_argument("--timeout", type=int, default=10, help="Per-request timeout in seconds.")
    args = ap.parse_args()

    targets = json.loads(Path(args.input).read_text(encoding="utf-8"))
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(probe_target, t, out_dir, args.timeout) for t in targets]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    order = {t["id"]: i for i, t in enumerate(targets)}
    results.sort(key=lambda r: order.get(r["id"], 9999))

    summary_path = out_dir / "summary.json"
    summary_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    ok_cnt = sum(1 for r in results if r["ok"])
    print(f"Probed {len(results)} targets: {ok_cnt} OK, {len(results) - ok_cnt} failed/skipped")
    for r in results:
        if r["ok"]:
            em = " [EM]" if r["has_emeritus"] else ""
            print(
                f"OK   | {r['id']:<20} | {r['bytes']:>7}B | mail:{r['mailtos']:>3} | prof:{r['profile_links']:>4}{em} | {r['url']}"
            )
        else:
            print(f"FAIL | {r['id']:<20} | {r['err']:<22} | {r['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
