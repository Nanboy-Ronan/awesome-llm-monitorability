#!/usr/bin/env python3
"""Validate the resource catalog and render its GitHub README sections."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"
MODALITIES = {
    "behavioral": "Behavioral monitoring",
    "cot": "Chain-of-thought monitoring",
    "white-box": "White-box monitoring",
    "hybrid": "Hybrid monitoring",
}
TYPES = {
    "paper": "Papers",
    "benchmark": "Benchmarks",
    "dataset": "Datasets",
    "tool": "Tools",
    "report": "Reports",
}
STAGES = ("training", "evaluation", "inference")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
REQUIRED = set("id modality type year publication stages targets url title summary checked_on".split())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valid_url(value):
    if not isinstance(value, str) or re.search(r"\s|[<>]", value):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.hostname) and parsed.username is None


def validate(catalog):
    require(catalog.get("schema_version") == 1, "Expected catalog schema version 1")
    cutoff = date.fromisoformat(catalog["search_cutoff"])
    entries = catalog["entries"]
    require(isinstance(entries, list) and entries, "Expected a nonempty entry list")
    ids = set()
    urls = set()
    for entry in entries:
        require(REQUIRED <= entry.keys() <= REQUIRED | {"links", "systems", "organizations"}, f"Invalid fields: {entry}")
        key = entry["id"]
        require(SLUG.fullmatch(key) and key not in ids, f"Invalid or duplicate ID: {key}")
        ids.add(key)
        require(entry["modality"] in MODALITIES, f"{key}: unknown modality")
        require(entry["type"] in TYPES, f"{key}: unknown type")
        stages = entry["stages"]
        require(
            isinstance(stages, list) and stages and stages == [stage for stage in STAGES if stage in stages],
            f"{key}: stages must be unique and in lifecycle order",
        )
        targets = entry["targets"]
        require(
            isinstance(targets, list) and targets and all(SLUG.fullmatch(tag) for tag in targets)
            and len(set(targets)) == len(targets),
            f"{key}: expected unique lowercase topic tags",
        )
        checked = date.fromisoformat(entry["checked_on"])
        year = entry["year"]
        require(checked <= date.today(), f"{key}: future source check")
        require(
            (year is None and entry["type"] == "tool") or (type(year) is int and 1900 <= year <= checked.year),
            f"{key}: invalid year",
        )
        for field in ("title", "summary", "publication"):
            value = entry[field]
            require(isinstance(value, str) and value.strip() and "\n" not in value, f"{key}: invalid {field}")
        for field in ("systems", "organizations"):
            if field in entry:
                labels = entry[field]
                require(
                    isinstance(labels, list) and labels and all(
                        isinstance(label, str) and label.strip() and "|" not in label and "\n" not in label
                        for label in labels
                    ) and len(set(labels)) == len(labels),
                    f"{key}: invalid {field}",
                )
        url = entry["url"]
        require(valid_url(url), f"{key}: invalid primary URL")
        canonical = url.rstrip("/")
        require(canonical not in urls, f"{key}: duplicate primary URL")
        urls.add(canonical)
        for label, link in entry.get("links", {}).items():
            require(label.strip() and valid_url(link), f"{key}: invalid supporting link")
    require(cutoff <= max(date.fromisoformat(entry["checked_on"]) for entry in entries), "Cutoff follows all source checks")


def markdown_link(label, url):
    label = label.replace("[", "\\[").replace("]", "\\]")
    url = url.replace("(", "%28").replace(")", "%29")
    return f"[{label}]({url})"


def render_entry(entry):
    publication = entry["publication"]
    if entry["year"] is not None:
        publication = f"{entry['year']} · {publication}"
    stages = ", ".join(stage.title() for stage in entry["stages"])
    metadata = f"{publication} · {MODALITIES[entry['modality']]} · {stages}"
    links = " · ".join(markdown_link(label, url) for label, url in entry.get("links", {}).items())
    extras = f" {links}" if links else ""
    title = markdown_link(entry["title"], entry["url"])
    return f"- <a id=\"{entry['id']}\"></a>**{title}** — {entry['summary']} *({metadata})*{extras}"


def render_catalog(entries):
    counts = Counter(entry["type"] for entry in entries)
    coverage = ", ".join(f"{counts[kind]} {label.lower()}" for kind, label in TYPES.items())
    sections = [f"The catalog contains **{len(entries)} resources** ({coverage}). Stage tags can overlap."]
    sorted_entries = sorted(entries, key=lambda entry: (-(entry["year"] or 0), entry["title"].casefold()))
    for modality, heading in MODALITIES.items():
        papers = [render_entry(entry) for entry in sorted_entries if entry["type"] == "paper" and entry["modality"] == modality]
        sections.append(f"## {heading}\n\n" + "\n".join(papers))

    groups = [
        ("Benchmarks and datasets", ("benchmark", "dataset")),
        ("Tools and instrumentation", ("tool",)),
        ("Industry and independent research reports", ("report",)),
    ]
    for heading, kinds in groups:
        sections.append(f"## {heading}")
        for kind in kinds:
            if len(kinds) > 1:
                sections.append(f"### {TYPES[kind]}")
            sections.append("\n".join(render_entry(entry) for entry in sorted_entries if entry["type"] == kind))
    return "\n\n".join(sections)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the README differs from the catalog")
    options = parser.parse_args()
    try:
        catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
        validate(catalog)
        readme = ROOT / "README.md"
        current = readme.read_text(encoding="utf-8")
        require(current.count(START) == current.count(END) == 1, "Expected one pair of README catalog markers")
        prefix, _, remainder = current.partition(START)
        _, marker, suffix = remainder.partition(END)
        require(marker == END, "README catalog markers are out of order")
        generated = f"{prefix}{START}\n\n{render_catalog(catalog['entries'])}\n\n{END}{suffix}"
        if options.check:
            require(current == generated, "README catalog is stale. Run python3 scripts/update_readme.py")
        elif current != generated:
            readme.write_text(generated, encoding="utf-8")
        print(f"Validated {len(catalog['entries'])} catalog records.")
    except (KeyError, ValueError, TypeError, AttributeError, OSError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
