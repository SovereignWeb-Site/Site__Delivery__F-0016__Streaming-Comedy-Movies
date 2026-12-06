"""Build the offline Image Lab from its original JPEGs and manually written shot notes."""

import base64
import io
import json
from pathlib import Path

from PIL import Image, ImageOps


HERE = Path(__file__).resolve().parent
VAULT = HERE.parents[1]


def preview(source):
    with Image.open(source) as original:
        if original.format != "JPEG":
            raise ValueError(f"Expected a JPEG image at {source}")
        image = ImageOps.exif_transpose(original).convert("RGB")
        image.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
        for quality in (87, 80, 71, 61):
            encoded = io.BytesIO()
            image.save(encoded, "JPEG", quality=quality, optimize=True)
            if encoded.tell() <= 320_000:
                break
        return {
            "image": "data:image/jpeg;base64," + base64.b64encode(encoded.getvalue()).decode("ascii"),
            "width": image.width,
            "height": image.height,
        }


def build():
    version = (VAULT / "VERSION").read_text(encoding="utf-8").strip()
    release = json.loads((VAULT / "versions" / f"{version}.json").read_text(encoding="utf-8"))
    if release["version"] != version:
        raise ValueError("Studio version and Image Lab release must agree.")
    records = json.loads((HERE / "frames.json").read_text(encoding="utf-8"))
    if not records:
        raise ValueError("Image Lab needs a frame.")
    frames = []
    for item in records:
        copy = {field: item[field] for field in ("title", "beat", "alt", "note", "prompt")}
        copy.update(preview(HERE / item["file"]))
        frames.append(copy)
    html = (HERE / "gallery.template.html").read_text(encoding="utf-8")
    for marker, data in (("__RELEASE__", release), ("__FRAMES__", frames)):
        if html.count(marker) != 1:
            raise ValueError(f"Expected one {marker} marker")
        payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        html = html.replace(marker, payload.replace("<", r"\u003c"))
    (HERE / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build()
