#!/usr/bin/env python3
"""List saved posts from an Instagram "Download your information" export.

Usage: parse_export.py <export folder, .zip, .json or .html file> [--csv]

Instagram changes the export layout from time to time, so this does not rely on
exact key names. It walks every JSON file whose path mentions "saved" and pulls
out each instagram.com post link with the nearest creator name, timestamp and
collection name. HTML exports are read by link and nearby text.

Output: one JSON object per line (or CSV with --csv):
  {"url", "shortcode", "creator", "saved_at", "collection"}
The export never contains captions or images, only these fields.
"""
import csv
import html
import io
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

POST_RE = re.compile(r"https?://(?:www\.)?instagram\.com/(?:[\w.]+/)?(?:p|reel|reels|tv)/([\w-]+)/?")


def ts_to_iso(value):
    try:
        return datetime.fromtimestamp(int(value), tz=timezone.utc).date().isoformat()
    except (TypeError, ValueError, OSError, OverflowError):
        return ""


def collection_header(node):
    """Return the collection name if this dict is a collection header row, else None."""
    smd = node.get("string_map_data") if isinstance(node, dict) else None
    if not isinstance(smd, dict):
        return None
    has_link = any(isinstance(v, dict) and isinstance(v.get("href"), str) for v in smd.values())
    name = smd.get("Name")
    if not has_link and isinstance(name, dict) and name.get("value"):
        return name["value"]
    return None


def walk(node, creator="", collection="", out=None):
    """Recursively find post links; carry the closest creator/title and collection down.

    In collection exports a header row ("Name": collection) is followed by its posts
    as siblings in the same list, so lists track the current collection in order.
    """
    if out is None:
        out = []
    if isinstance(node, dict):
        title = node.get("title")
        if isinstance(title, str) and title and title.lower() != "collection":
            creator = title
        smd = node.get("string_map_data")
        if isinstance(smd, dict):
            name = smd.get("Name")
            if isinstance(name, dict) and name.get("href") and name.get("value"):
                creator = name["value"]
        href = node.get("href")
        if isinstance(href, str) and POST_RE.search(href):
            out.append({"url": href, "creator": creator, "saved_at": ts_to_iso(node.get("timestamp")),
                        "collection": collection})
        stamp = ""
        if isinstance(smd, dict):
            for v in smd.values():
                if isinstance(v, dict) and v.get("timestamp") and not v.get("href"):
                    stamp = ts_to_iso(v["timestamp"])
        before = len(out)
        for v in node.values():
            walk(v, creator, collection, out)
        for r in out[before:]:
            if not r["saved_at"] and stamp:
                r["saved_at"] = stamp
    elif isinstance(node, list):
        current = collection
        for v in node:
            header = collection_header(v)
            if header is not None:
                current = header
                continue
            walk(v, creator, current, out)
    elif isinstance(node, str):
        if POST_RE.search(node) and node.strip().startswith("http"):
            out.append({"url": node.strip(), "creator": creator, "saved_at": "", "collection": collection})
    return out


def from_html(text):
    out = []
    for m in re.finditer(r'href="([^"]+)"', text):
        url = html.unescape(m.group(1))
        if POST_RE.search(url):
            before = re.sub(r"<[^>]+>", " ", text[max(0, m.start() - 400):m.start()])
            words = before.split()
            out.append({"url": url, "creator": words[-1] if words else "", "saved_at": "", "collection": ""})
    return out


def read_files(path):
    """Yield (name, text) for saved-related JSON/HTML files in a folder, zip or single file."""
    p = Path(path)
    if p.is_file() and p.suffix == ".zip":
        with zipfile.ZipFile(p) as z:
            for n in z.namelist():
                if "saved" in n.lower() and n.endswith((".json", ".html")):
                    yield n, z.read(n).decode("utf-8", "replace")
    elif p.is_file():
        yield p.name, p.read_text("utf-8", "replace")
    else:
        for f in sorted(p.rglob("*")):
            if f.is_file() and "saved" in str(f).lower() and f.suffix in (".json", ".html"):
                yield str(f), f.read_text("utf-8", "replace")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    rows = []
    for name, text in read_files(args[0]):
        if name.endswith(".json"):
            try:
                rows += walk(json.loads(text))
            except json.JSONDecodeError:
                continue
        else:
            rows += from_html(text)
    by_code = {}
    for r in rows:
        code = POST_RE.search(r["url"]).group(1)
        if code in by_code:
            kept = by_code[code]
            for k in ("creator", "saved_at", "collection"):
                if not kept[k] and r[k]:
                    kept[k] = r[k]
            continue
        r["shortcode"] = code
        r["url"] = f"https://www.instagram.com/p/{code}/"
        by_code[code] = r
    unique = list(by_code.values())
    unique.sort(key=lambda r: r["saved_at"], reverse=True)
    if "--csv" in sys.argv:
        w = csv.DictWriter(sys.stdout, fieldnames=["url", "shortcode", "creator", "saved_at", "collection"])
        w.writeheader()
        w.writerows(unique)
    else:
        for r in unique:
            print(json.dumps(r, ensure_ascii=False))
    print(f"{len(unique)} saved posts found", file=sys.stderr)


if __name__ == "__main__":
    main()
