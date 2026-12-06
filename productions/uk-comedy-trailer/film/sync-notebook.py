"""Refresh the project README in the Vault Notebook, or use --check to verify it."""

import argparse
import html
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()
    project = Path(__file__).resolve().parents[1]
    notebook = project.parents[1] / "index.html"
    source = notebook.read_bytes()
    marker = b'<template id="trailer-readme">'
    if source.count(marker) != 1:
        parser.exit(1, "Expected one trailer README template in the Notebook.\n")
    before, _, remainder = source.partition(marker)
    current, closing, after = remainder.partition(b"</template>")
    if not closing:
        parser.exit(1, "The trailer README template is missing its closing tag.\n")
    readme = (project / "README.md").read_text(encoding="utf-8")
    expected = html.escape(readme, quote=False).encode("utf-8")
    if current == expected:
        return
    if args.check:
        parser.exit(1, "Notebook README is stale. Run sync-notebook.py to refresh it.\n")
    notebook.write_bytes(before + marker + expected + closing + after)


if __name__ == "__main__":
    main()
