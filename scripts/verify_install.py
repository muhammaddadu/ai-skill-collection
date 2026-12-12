#!/usr/bin/env python3
"""Check both flat installations without changing links or reading account data."""
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[1]


def entries(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield line.strip()


def verify(home):
    errors = []
    sources = {p.parent.name: p.parent for p in REPO.glob("*/*/SKILL.md")
               if p.parts[-3] != "retired"}
    retired = [(domain, old) for domain, old, *_ in
               (line.split() for line in entries(REPO / "retired/merged.tsv"))]
    retired.extend(("3-delivery", line.split()[0])
                   for line in entries(REPO / "retired/ui-skills.tsv"))
    for client, commands in (("codex", "prompts"), ("claude", "commands")):
        base = home / ("." + client)
        root = base / "skills"
        names = list(entries(REPO / "manifests" / (client + ".txt")))
        links = [(root / name, sources.get(name), "SKILL.md") for name in names]
        links.extend((base / commands / path.name, path, "")
                     for path in (REPO / "commands").glob("*.md"))
        for path, expected, suffix in links:
            try:
                if not expected or not path.is_symlink() or not path.samefile(expected):
                    errors.append(f"{path} should link to {expected}")
                    continue
                (path / suffix).read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                errors.append(f"{path}: {exc}")
        for domain, name in retired:
            path = root / name
            if path.is_symlink() and path.readlink() == REPO / domain / name:
                errors.append(f"stale repository link: {path}")
        print(f"{client}: checked {len(names)} skills and {len(links)-len(names)} commands")
    return errors


if __name__ == "__main__":
    problems = verify(Path.home())
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(bool(problems))
