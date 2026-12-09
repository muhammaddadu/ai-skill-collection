---
name: ui-design-system-search
description: "Look up color palettes, font pairings, charts, UI patterns or stack recommendations by keyword in the local design catalog. Generate a proposed design system from a brief."
---

# Search the design catalog

Deliver a short recommendation with the query, relevant matches and why they suit the actual content. Use Python 3 and the bundled [search command](scripts/search.py). Resolve the script relative to this skill's directory, including when installed as a symlink. The examples below run from that directory.

```sh
python3 scripts/search.py "compare monthly revenue by region" --domain chart -n 3
python3 scripts/search.py "editorial serif" --domain typography
python3 scripts/search.py "sheet navigation" --stack swiftui
python3 scripts/search.py "accessible service directory" --design-system --format markdown
```

Use a targeted domain for a narrow question. Run `--help` for the supported domains and stacks. A complete recommendation combines product, style, color, layout and typography. Search results are candidate choices. Check actual content, contrast, platform, font availability, existing tokens and the user’s preferences before adoption.

Return results in chat unless the user wants persistent project files. For a new saved proposal, pass `--design-system --persist -p "Project Name" --output-dir "<project directory>"`; `--page "dashboard"` adds a page override. Inspect existing files first. The tool writes beneath the selected directory in `design-system/<project-slug>/`, including `MASTER.md` and any page overrides.
