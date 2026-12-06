"""Edit layouts.template.html, then run this file to rebuild the offline comparison."""

import base64
import hashlib
import io
import json
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
VAULT = HERE.parents[1]
PRODUCTION = VAULT / "productions/uk-comedy-trailer"


def film_cards():
    manifest = json.loads((PRODUCTION / "assets/manifest.json").read_text())
    assets = {record["title"]: record for record in manifest["stills"]}
    movies = json.loads((PRODUCTION / "data/movies.json").read_text())["movies"]
    result = []
    for movie in movies:
        still = assets[movie["title"]]
        original = (PRODUCTION / still["local_path"]).read_bytes()
        if hashlib.sha256(original).hexdigest() != still["sha256"]:
            raise ValueError(f"Still checksum failed for {movie['title']}")
        with Image.open(io.BytesIO(original)) as image:
            image.thumbnail((720, 600), Image.Resampling.LANCZOS)
            buffer = io.BytesIO()
            image.convert("RGB").save(buffer, format="JPEG", quality=76, optimize=True)
        result.append({
            "title": movie["title"], "service": movie["platform"], "rank": movie["rank"],
            "hook": movie["hook"], "year": movie["year"], "alt": still["alt"], "focus": still["focus"],
            "image": "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii"),
        })
    return result


def main():
    version = (VAULT / "VERSION").read_text().strip()
    release = json.loads((VAULT / "versions" / f"{version}.json").read_text())
    if release["version"] != version:
        raise ValueError("Studio version and release record disagree")
    source = (HERE / "layouts.template.html").read_text()
    for marker, content in (("__FILMS__", film_cards()), ("__RELEASE__", release)):
        if source.count(marker) != 1:
            raise ValueError(f"Expected one {marker} placeholder")
        payload = json.dumps(content, ensure_ascii=False, separators=(",", ":"))
        source = source.replace(marker, payload.replace("<", r"\u003c"))
    (HERE / "index.html").write_text(source)


if __name__ == "__main__":
    main()
