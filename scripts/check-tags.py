#!/usr/bin/env python3
"""Check every blueprint's tags against the vocabulary in TAXONOMY.md."""
import json
import os
import re
import sys

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_EXTRA_TAGS = 3


def table_names(markdown, heading):
    """Backticked names in the first column of the table under `## heading`."""
    section = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", markdown, re.M | re.S)
    if not section:
        sys.exit(f"TAXONOMY.md has no '## {heading}' section")
    return re.findall(r"^\| `([^`]+)` \|", section.group(1), re.M)


taxonomy = open(os.path.join(root, "TAXONOMY.md"), encoding="utf-8").read()
categories = table_names(taxonomy, "Categories")
tags = table_names(taxonomy, "Tags")
problems = [f"TAXONOMY.md: {name!r} is not kebab-case" for name in categories + tags if not KEBAB.match(name)]
problems += [f"TAXONOMY.md: {name!r} is both a category and a tag" for name in set(categories) & set(tags)]

blueprints = os.path.join(root, "blueprints")
for name in sorted(os.listdir(blueprints)):
    path = os.path.join(blueprints, name, "meta.json")
    if not os.path.isfile(path):
        continue
    entry_tags = json.load(open(path, encoding="utf-8")).get("tags")
    if not isinstance(entry_tags, list) or not entry_tags or not all(isinstance(t, str) for t in entry_tags):
        problems.append(f"{name}: tags must be a non-empty list of strings")
        continue
    first, extra = entry_tags[0], entry_tags[1:]
    if first not in categories:
        problems.append(f"{name}: the first tag {first!r} is not a category")
    for tag in extra:
        if tag in categories:
            problems.append(f"{name}: {tag!r} is a category; a template has exactly one, first")
        elif tag not in tags:
            problems.append(f"{name}: unknown tag {tag!r} (see TAXONOMY.md)")
    if len(extra) > MAX_EXTRA_TAGS:
        problems.append(f"{name}: {len(extra)} tags after the category; at most {MAX_EXTRA_TAGS}")
    if len(set(entry_tags)) != len(entry_tags):
        problems.append(f"{name}: a tag is listed twice")

if problems:
    print("\n".join(problems), file=sys.stderr)
    sys.exit(1)
print(f"tags ok: {len(categories)} categories, {len(tags)} tags")
