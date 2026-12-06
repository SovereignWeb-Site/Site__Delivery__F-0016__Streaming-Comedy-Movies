"""Refresh the studio's offline pages from the manually maintained release and film sources.

Run with Python 3.11+ and Pillow. Pass --check to test the checked-in pages for drift.
"""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


VAULT = Path(__file__).resolve().parents[1]
FILM = Path("productions/uk-comedy-trailer/film")
OUTPUTS = (Path("index.html"), FILM / "index.html", Path("experiments/index.html"),
           Path("experiments/titles/index.html"), Path("experiments/images/index.html"))


def refresh_chapters(root):
    movies = json.loads((root / FILM.parent / "data/movies.json").read_text(encoding="utf-8"))["movies"]
    chapters = [{key: movie[key] for key in ("title", "platform")} for movie in movies]
    payload = json.dumps(chapters, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    notebook = root / "index.html"
    source = notebook.read_text(encoding="utf-8")
    marker = re.compile(r'(<script id="chapter-fallback" type="application/json">).*?(</script>)', re.S)
    updated, count = marker.subn(lambda match: match[1] + payload + match[2], source)
    if count != 1:
        raise ValueError("The homepage needs one chapter-fallback script.")
    if source != updated:
        notebook.write_text(updated, encoding="utf-8")


def build(root):
    refresh_chapters(root)
    commands = (
        (FILM / "build.py",),
        ("experiments/build.py",),
        ("experiments/titles/build.py",),
        ("experiments/images/build.py",),
        (FILM / "sync-notebook.py",),
        ("admin/check-version.py", "--sync"),
    )
    for path, *args in commands:
        subprocess.run([sys.executable, str(root / path), *args], cwd=root, check=True)


def check():
    # The build sources are small. The encrypted vault store and finished MP4s are
    # unnecessary for rebuilding HTML from the verified JPEGs.
    with TemporaryDirectory(prefix="studio-build-") as temp:
        staging = Path(temp) / "studio"
        shutil.copytree(VAULT, staging, ignore=shutil.ignore_patterns(
            ".sg_vault", ".git", "__pycache__", "*.mp4", Path(temp).name,
        ))
        build(staging)
        stale = [str(path) for path in OUTPUTS
                 if not (VAULT / path).is_file() or (VAULT / path).read_bytes() != (staging / path).read_bytes()]
    if stale:
        raise SystemExit("Refresh the studio pages with python admin/build.py\n" + "\n".join(stale))
    print("All studio pages match their sources and the manual release record.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare a fresh build with the checked-in HTML")
    if parser.parse_args().check:
        check()
    else:
        build(VAULT)
