"""Build the offline transition study with the production's verified stills."""

import base64
import hashlib
import io
import json
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROJECT = ROOT / "productions/uk-comedy-trailer"
TITLES = ("Home Alone", "The Man with the Bag")


def previews():
    records = json.loads((PROJECT / "assets/manifest.json").read_text())["stills"]
    by_title = {record["title"]: record for record in records}
    result = []
    for title in TITLES:
        record = by_title[title]
        original = (PROJECT / record["local_path"]).read_bytes()
        if hashlib.sha256(original).hexdigest() != record["sha256"]:
            raise ValueError(f"Still checksum failed for {title}")
        with Image.open(io.BytesIO(original)) as image:
            image.thumbnail((960, 770), Image.Resampling.LANCZOS)
            encoded = io.BytesIO()
            image.convert("RGB").save(encoded, "JPEG", quality=84, optimize=True)
        result.append("data:image/jpeg;base64," + base64.b64encode(encoded.getvalue()).decode("ascii"))
    return result


def main():
    version = (ROOT / "VERSION").read_text().strip()
    release = json.loads((ROOT / "versions" / f"{version}.json").read_text())
    template = (HERE / "study.template.html").read_text()
    for marker, value in (("__STILLS__", previews()), ("__RELEASE__", release)):
        if template.count(marker) != 1:
            raise ValueError(f"Expected one {marker} marker")
        payload = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        template = template.replace(marker, payload.replace("<", r"\u003c"))
    (HERE / "index.html").write_text(template, encoding="utf-8")


if __name__ == "__main__":
    main()
