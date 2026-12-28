"""Replace the tracker section of the profile README."""

from __future__ import annotations

import sys
from pathlib import Path

START = "<!-- tracker:start -->"
END = "<!-- tracker:end -->"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: update_readme.py PROFILE.md", file=sys.stderr)
        return 2
    section = Path(argv[1]).read_text(encoding="utf-8").strip()
    if not section.startswith("## GitHub activity"):
        print("profile markdown is missing the GitHub activity section", file=sys.stderr)
        return 1
    readme_path = Path("README.md")
    readme = readme_path.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        print("README.md is missing the tracker markers", file=sys.stderr)
        return 1
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    updated = f"{before}{START}\n{section}\n\n{END}{after}"
    if updated != readme:
        readme_path.write_text(updated, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
