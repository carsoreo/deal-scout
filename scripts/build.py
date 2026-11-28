#!/usr/bin/env python3
"""Build a single-file buy-list page from a deals.json file.

    python scripts/build.py deals.json -o deals.html     # validate, then write the page
    python scripts/build.py deals.json --check           # validate only

The page is one HTML file with the data inlined, so it opens from disk, attaches to an
email, or publishes anywhere static. Standard library only.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"
VERDICTS = {"buy", "haggle", "fair", "wait", "skip", "bought"}
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL = re.compile(r"^https?://\S+$", re.I)
DATA_BLOCK = re.compile(r'(<script type="application/json" id="deals-data">)(.*?)(</script>)', re.S)


def problems(data):
    """Return a list of human-readable problems; empty means the data is good to build."""
    out = []
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if not isinstance(data, dict):
        return ["top level must be an object"]
    lists = data.get("lists")
    if not isinstance(lists, list) or not lists:
        return ["'lists' must be a non-empty array"]
    seen = set()
    for li, lst in enumerate(lists):
        where = f"lists[{li}]"
        lid = lst.get("id") if isinstance(lst, dict) else None
        if not isinstance(lid, str) or not SLUG.match(lid):
            out.append(f"{where}.id must be lowercase letters, digits and hyphens (it becomes the page's #link)")
        elif lid in seen:
            out.append(f"{where}.id '{lid}' is used twice")
        seen.add(lid)
        for si, sec in enumerate((lst or {}).get("sections") or []):
            swhere = f"{where}.sections[{si}]"
            if not isinstance(sec.get("name"), str) or not sec["name"].strip():
                out.append(f"{swhere}.name is required")
            for ii, it in enumerate(sec.get("items") or []):
                iwhere = f"{swhere}.items[{ii}] ({it.get('name', '?')!r})"
                if not isinstance(it.get("name"), str) or not it["name"].strip():
                    out.append(f"{iwhere}: name is required")
                if it.get("verdict") not in VERDICTS:
                    out.append(f"{iwhere}: verdict must be one of {sorted(VERDICTS)}")
                if it.get("price") is not None and not num(it["price"]):
                    out.append(f"{iwhere}: price must be a number or null (use priceText for '~$95')")
                for key in ("url",):
                    if it.get(key) and not URL.match(str(it[key])):
                        out.append(f"{iwhere}: {key} must start with http:// or https://")
                if it.get("checked") and not DAY.match(str(it["checked"])):
                    out.append(f"{iwhere}: checked must be a date like 2026-11-28")
                hist = it.get("history")
                if hist is not None:
                    low, high, avg = hist.get("low"), hist.get("high"), hist.get("avg")
                    if not (num(low) and num(high) and low < high):
                        out.append(f"{iwhere}: history needs numeric low < high")
                    elif avg is not None and not (num(avg) and low <= avg <= high):
                        out.append(f"{iwhere}: history.avg must sit between low and high")
                for ki, extra in enumerate(it.get("links") or []):
                    if not extra.get("label") or not URL.match(str(extra.get("url", ""))):
                        out.append(f"{iwhere}: links[{ki}] needs a label and an http(s) url")
    return out


def dumps(data):
    """Pretty JSON with each item on one line, so one row is easy to find and edit in place."""
    items = []

    def stash(obj):
        if isinstance(obj, dict):
            if "name" in obj and "verdict" in obj:
                items.append(json.dumps(obj, ensure_ascii=False))
                return f"\x00{len(items) - 1}\x00"
            return {k: stash(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [stash(v) for v in obj]
        return obj

    text = json.dumps(stash(data), ensure_ascii=False, indent=1)
    text = re.sub(r'"\\u0000(\d+)\\u0000"', lambda m: items[int(m[1])], text)
    return text.replace("</", "<\\/")  # a product name containing </script> must not end the data block


def build(data, template=TEMPLATE):
    page = Path(template).read_text(encoding="utf-8")
    if not DATA_BLOCK.search(page):
        raise SystemExit(f"{template}: no deals-data block to fill")
    page = DATA_BLOCK.sub(lambda m: f"{m[1]}\n{dumps(data)}\n{m[3]}", page, count=1)
    title = html.escape(str(data.get("title") or "Buy list"))
    return re.sub(r"<title>.*?</title>", lambda m: f"<title>{title}</title>", page, count=1, flags=re.S)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("data", help="path to deals.json")
    ap.add_argument("-o", "--out", help="page to write (default: next to the data, .html)")
    ap.add_argument("--template", default=str(TEMPLATE))
    ap.add_argument("--check", action="store_true", help="validate only")
    args = ap.parse_args(argv)

    src = Path(args.data)
    data = json.loads(src.read_text(encoding="utf-8"))
    bad = problems(data)
    if bad:
        print(f"{src}: {len(bad)} problem(s)", file=sys.stderr)
        for line in bad:
            print("  - " + line, file=sys.stderr)
        return 1
    n = sum(len(s.get("items") or []) for l in data["lists"] for s in l.get("sections") or [])
    if args.check:
        print(f"{src}: ok, {n} items")
        return 0
    out = Path(args.out) if args.out else src.with_suffix(".html")
    out.write_text(build(data, args.template), encoding="utf-8")
    print(f"{out}: {n} items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
