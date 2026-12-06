"""Build the self-contained review player from the film data and verified local images."""

import base64
import hashlib
import json
from pathlib import Path

FILM = Path(__file__).resolve().parent
PROJECT = FILM.parent
VAULT = PROJECT.parents[1]


def build():
    version = (VAULT / "VERSION").read_text().strip()
    release = json.loads((VAULT / "versions" / f"{version}.json").read_text())
    if release["version"] != version:
        raise ValueError("The release record must match VERSION")
    movies = json.loads((PROJECT / "data/movies.json").read_text())["movies"]
    manifest = json.loads((PROJECT / "assets/manifest.json").read_text())
    stills = {entry["title"]: entry for entry in manifest["stills"]}
    embedded = []
    for movie in movies:
        still = stills[movie["title"]]
        image = (PROJECT / still["local_path"]).read_bytes()
        if hashlib.sha256(image).hexdigest() != still["sha256"]:
            raise ValueError(f"Image checksum mismatch for {movie['title']}")
        data_uri = "data:image/jpeg;base64," + base64.b64encode(image).decode("ascii")
        embedded.append({
            **movie,
            "image": data_uri,
            "imageKind": "still",
            "imageAlt": still["alt"],
            "focus": still["focus"],
            "credit": still["credit"],
        })

    template = (FILM / "player.template.html").read_text()
    marker = "__PROMO_DATA__"
    if template.count(marker) != 1:
        raise ValueError("The player template must contain one movie-data placeholder")
    payload = json.dumps({"movies": embedded, "release": release}, ensure_ascii=False, separators=(",", ":"))
    (FILM / "index.html").write_text(template.replace(marker, payload.replace("<", r"\u003c")))


if __name__ == "__main__":
    build()
