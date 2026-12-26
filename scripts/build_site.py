#!/usr/bin/env python3
"""Build the GitHub Pages search catalog from reviewed resource records."""

import argparse
import csv
from html import escape
import json
from pathlib import Path
from shutil import copyfile
from string import Template

from update_readme import MODALITIES, ROOT, STAGES, validate

REPOSITORY = "https://github.com/Nanboy-Ronan/awesome-llm-monitorability"
CANONICAL = "https://nanboy-ronan.github.io/awesome-llm-monitorability/"
FILTERS = {
    "stage": "Lifecycle stage",
    "access": "Monitoring access",
    "target": "Topic",
    "system": "Model type",
    "kind": "Resource type",
    "artifact": "Linked artifact",
    "organization": "Organization",
}


def artifacts(entry):
    labels = set(entry.get("links", {}))
    if entry["type"] == "dataset":
        labels.add("Dataset")
    if entry["url"].startswith("https://github.com/"):
        labels.add("Code")
    return sorted(labels & {"Code", "Dataset", "Project repository", "Suite", "Model"})


def facets(entry):
    return {
        "stage": entry["stages"],
        "access": [entry["modality"]],
        "target": entry["targets"],
        "system": entry.get("systems", []),
        "kind": [entry["type"]],
        "artifact": artifacts(entry),
        "organization": entry.get("organizations", []),
    }


def label(name, value):
    if name == "access":
        return MODALITIES[value].removesuffix(" monitoring")
    if name == "kind":
        return {
            "paper": "Paper", "benchmark": "Benchmark", "dataset": "Dataset",
            "tool": "Tool", "report": "Report",
        }[value]
    if name in {"target", "stage"}:
        return value.replace("-", " ").capitalize()
    return value


def render_controls(rows):
    controls = []
    for name, heading in FILTERS.items():
        values = {value for row in rows for value in row[name]}
        ordered = [stage for stage in STAGES if stage in values] if name == "stage" else sorted(values)
        options = "".join(f'<option value="{escape(value)}">{escape(label(name, value))}</option>' for value in ordered)
        controls.append(f'<label>{heading}<select name="{name}"><option value="">All</option>{options}</select></label>')
    return "\n".join(controls)


def link(title, url):
    return f'<a href="{escape(url)}">{escape(title)}</a>'


def render_card(entry, row):
    attributes = " ".join(f'data-{name}="{escape("|".join(values))}"' for name, values in row.items())
    parts = [label("kind", entry["type"])]
    if entry["year"]:
        parts.append(str(entry["year"]))
    parts.extend([entry["publication"], ", ".join(row["stage"])])
    supporting = " · ".join(link(title, url) for title, url in entry.get("links", {}).items())
    extras = f'<p class="artifacts">{supporting}</p>' if supporting else ""
    return (
        f'<article class="card" id="{escape(entry["id"])}" {attributes}>'
        f'<div class="channel">{escape(label("access", entry["modality"]))}</div>'
        f'<div class="record"><h3>{link(entry["title"], entry["url"])}</h3><p>{escape(entry["summary"])}</p>'
        f'<p class="meta">{escape(" · ".join(parts))}</p>{extras}</div></article>'
    )


def write_exports(output, catalog_path, entries):
    copyfile(catalog_path, output / "catalog.json")
    fields = ["id", "title", "type", "year", "publication", "modality", "stages", "targets",
              "systems", "organizations", "url", "links", "summary", "checked_on"]
    with (output / "catalog.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for entry in entries:
            row = dict(entry)
            for field in ("stages", "targets", "systems", "organizations"):
                row[field] = "; ".join(row.get(field, []))
            row["links"] = json.dumps(row.get("links", {}), ensure_ascii=False)
            writer.writerow(row)

    records = []
    for entry in entries:
        title = entry["title"].replace("\\", r"\textbackslash{}").replace("{", r"\{").replace("}", r"\}")
        fields = [f"  title = {{{{{title}}}}}", f"  url = {{{entry['url']}}}"]
        if entry["year"]:
            fields.append(f"  year = {{{entry['year']}}}")
        fields.append("  note = {Catalog record. See the linked primary source for the full citation}")
        records.append(f"@misc{{{entry['id']},\n" + ",\n".join(fields) + "\n}")
    (output / "catalog.bib").write_text("\n\n".join(records) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    source = ROOT / "data/catalog.json"
    catalog = json.loads(source.read_text(encoding="utf-8"))
    validate(catalog)
    entries = sorted(catalog["entries"], key=lambda entry: (-(entry["year"] or 0), entry["title"].casefold()))
    rows = [facets(entry) for entry in entries]
    cutoff = catalog["search_cutoff"]
    structured = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "Awesome LLM Monitorability Research Catalog",
        "url": CANONICAL,
        "description": "Curated bibliography of monitoring research, benchmarks, datasets, tools, and reports.",
        "isBasedOn": REPOSITORY,
        "distribution": [
            {"@type": "DataDownload", "contentUrl": CANONICAL + filename, "encodingFormat": encoding}
            for filename, encoding in (("catalog.json", "application/json"), ("catalog.csv", "text/csv"))
        ],
    }
    output.mkdir(parents=True, exist_ok=True)
    template = Template((ROOT / "site/index.html").read_text(encoding="utf-8"))
    html = template.substitute(
        canonical=CANONICAL,
        structured=json.dumps(structured, ensure_ascii=False).replace("<", "\\u003c"),
        repository=REPOSITORY,
        count=len(entries),
        cutoff=cutoff,
        filters=render_controls(rows),
        cards="\n".join(render_card(entry, row) for entry, row in zip(entries, rows, strict=True)),
    )
    (output / "index.html").write_text(html, encoding="utf-8")
    for filename in ("catalog.css", "catalog.js", "icon.svg"):
        copyfile(ROOT / "site" / filename, output / filename)
    for filename in ("monitorability-taxonomy.svg", "social-preview.png"):
        copyfile(ROOT / "assets" / filename, output / filename)
    write_exports(output, source, entries)
    (output / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{CANONICAL}</loc></url></urlset>\n", encoding="utf-8",
    )
    print(f"Built {len(entries)} resources in {output}")


if __name__ == "__main__":
    main()
