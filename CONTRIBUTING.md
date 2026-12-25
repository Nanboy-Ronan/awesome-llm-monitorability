# Contributing to Awesome LLM Monitorability

Additions and corrections are welcome. Start by checking whether the work or its artifact is already in the [catalog](data/catalog.json).

1. Open the proceedings, DOI landing page, author preprint, official documentation, or maintainer release. Prefer archival proceedings when available. Check the title, publication year, status, and that the source supports the description.
2. Check any linked code or data separately. Record availability at the linked location. Reserve installation and replication claims for work with execution evidence.
3. Add or update a record in `data/catalog.json`. Use a stable lowercase ID, one primary modality, the documented lifecycle stages, and existing topic tags where they fit. Record the date you actually checked the source in `checked_on`. See the [taxonomy](docs/taxonomy.md) and [search log](docs/research-methodology.md).
4. Summarize what was measured in one or two sentences. Include important access or setting limits. For a benchmark, identify its detection target, and for a report, name the organization. If the same artifact has several URLs, choose one canonical primary source and add useful supporting links to the same record.
5. Regenerate and validate the README. Commit the catalog and the generated change together.

```sh
python3 scripts/update_readme.py
python3 scripts/update_readme.py --check
```

The script uses the Python standard library. CI checks that the catalog is valid and the generated README is current. Review external sources when adding or updating entries. For a larger search update, record the query families, cutoff, and coverage changes in the search log.

## Catalog website

Build the static site with `python3 scripts/build_site.py --output _site`. GitHub Pages builds from `main`. The HTML includes the full catalog and works without JavaScript. JavaScript adds filtering and shareable URLs. Model-type and organization filters use the optional `systems` and `organizations` catalog fields. The artifact filter uses directly linked code or data. Add these labels only when supported by a checked source.

The website exports JSON, CSV, and a BibTeX source-link index. The index uses minimal records. Use the original sources for full author and venue citation metadata.
