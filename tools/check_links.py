"""Validates internal links, anchor targets, assets and inline id uniqueness."""
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HTML_FILES = []
for dirpath, _dirnames, filenames in os.walk(ROOT):
    if any(part in dirpath for part in (".git", "node_modules", "tools")):
        continue
    for fn in filenames:
        if fn.endswith(".html"):
            HTML_FILES.append(os.path.join(dirpath, fn))

errors = []
warnings = []

HREF_RE = re.compile(r'(?:href|src)="([^"]+)"')
ID_RE = re.compile(r'\sid="([^"]+)"')
# hrefs produced by JS templates are not literal; skip these prefixes
SKIP = ("mailto:", "tel:")

# Anchors that only exist after JavaScript runs (character.html fills #references
# in at runtime from js/articles.js, and the same-page #ref-N links on static
# pages are emitted by number_reference_lists at build time).
RUNTIME_IDS = {"references"}

ids_by_file = {}
for path in HTML_FILES:
    text = open(path, encoding="utf-8").read()
    ids_by_file[path] = set(ID_RE.findall(text))

for path in HTML_FILES:
    text = open(path, encoding="utf-8").read()
    rel_page = os.path.relpath(path, ROOT)
    dupe = defaultdict(int)
    for i in ID_RE.findall(text):
        dupe[i] += 1
    for k, v in dupe.items():
        if v > 1:
            warnings.append(f"{rel_page}: duplicate id '{k}' ({v}x)")

    for raw in HREF_RE.findall(text):
        if raw.startswith(SKIP) or raw.startswith("http") or raw.startswith("data:") or raw.startswith("//"):
            continue
        if raw.startswith("javascript:"):
            errors.append(f"{rel_page}: javascript: href")
            continue

        target, _, frag = raw.partition("#")
        target, _, _query = target.partition("?")
        if not target:
            # same-page anchor
            if frag and frag not in ids_by_file[path] and frag not in RUNTIME_IDS:
                errors.append(f"{rel_page}: broken same-page anchor '#{frag}'")
            continue

        resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
        if not os.path.exists(resolved):
            errors.append(f"{rel_page}: missing target '{raw}' -> {resolved}")
            continue

        if frag and resolved.endswith(".html"):
            if frag not in ids_by_file.get(resolved, set()) and frag not in RUNTIME_IDS:
                errors.append(f"{rel_page}: missing anchor '{frag}' in {os.path.relpath(resolved, ROOT)}")

# --- JS-driven links: check the hrefs declared inside articles.js ---------- #
js = os.path.join(ROOT, "js", "articles.js")
js_text = open(js, encoding="utf-8").read()
for href in re.findall(r"href:\s*'([^']+)'", js_text):
    target = href.split("#")[0].split("?")[0]
    resolved = os.path.join(ROOT, target.replace("/", os.sep))
    if not os.path.exists(resolved):
        errors.append(f"js/articles.js: search href missing -> {target}")
    if "#" in href and resolved.endswith(".html"):
        frag = href.split("#", 1)[1]
        if frag not in ids_by_file.get(resolved, set()) and frag not in RUNTIME_IDS:
            errors.append(f"js/articles.js: anchor '#{frag}' missing in {os.path.relpath(resolved, ROOT)}")

print("=" * 66)
print(f"checked {len(HTML_FILES)} html files")
if errors:
    print(f"\nERRORS ({len(errors)}):")
    for e in errors:
        print("  -", e)
else:
    print("\nNo broken internal links, anchors or assets.")
if warnings:
    print(f"\nWARNINGS ({len(warnings)}):")
    for w in warnings:
        print("  -", w)
print("=" * 66)
sys.exit(1 if errors else 0)
