"""Check the manually recorded video studio release and its offline views."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def embedded(source, marker):
    tag = re.compile(r'(<script\b(?=[^>]*\bid="' + marker + r'")[^>]*>)(.*?)(</script>)', re.S)
    matches = list(tag.finditer(source))
    require(len(matches) == 1, f"Expected one embedded release record with id {marker}.")
    return matches[0]


def release_number(value):
    require(re.fullmatch(r"v\d+\.\d+\.\d+", value) is not None,
            f"Invalid vault release number {value}.")
    return tuple(map(int, value[1:].split(".")))


def check(sync):
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    index = read_json("versions/index.json")
    entries = index["versions"]
    require(entries and version == index["current"] == entries[0]["version"],
            "VERSION and the first release in versions/index.json must agree.")
    previous = (-1, -1, -1)
    for entry in reversed(entries):
        number = entry["version"]
        parsed = release_number(number)
        require(parsed > previous, "Studio versions must increase in publication order.")
        previous = parsed
        require(entry["path"] == f"versions/{number}.json", f"Invalid record path for {number}.")
        record = read_json(entry["path"])
        for key in ("version", "date", "title"):
            require(record[key] == entry[key], f"{number} differs from its index entry at {key}.")
        require(record["commit_subject"].startswith(number + " "), f"Missing {number} in the commit subject.")
    release = read_json(entries[0]["path"])
    archive_versions = []
    for archive in index["archives"]:
        for entry in read_json(archive["path"])["versions"]:
            require((ROOT / entry["path"]).is_file(), f"Missing archived release {entry['path']}.")
            archive_versions.append(release_number(entry["version"]))
    require(all(release_number(version) > archived for archived in archive_versions),
            "Latest vault release must be newer than every archived Notebook version.")
    for path in ("experiments/index.html", "experiments/titles/index.html", "experiments/images/index.html"):
        page = (ROOT / path).read_text(encoding="utf-8")
        require(json.loads(embedded(page, "release-data").group(2)) == release,
                f"Rebuild {path} to refresh the embedded release.")
    programme = (ROOT / "productions/uk-comedy-trailer/film/index.html").read_text(encoding="utf-8")
    require(json.loads(embedded(programme, "promo-data").group(2))["release"] == release,
            "Rebuild the interactive programme to refresh the embedded release.")
    home = ROOT / "index.html"
    source = home.read_text(encoding="utf-8")
    fallback = embedded(source, "release-fallback")
    page = source
    if sync:
        payload = json.dumps(release, ensure_ascii=False, indent=2).replace("<", r"\u003c")
        page = page[:fallback.start(2)] + payload + page[fallback.end(2):]
    else:
        require(json.loads(fallback.group(2)) == release, "Homepage release details are stale. Run --sync.")
    badge = re.search(r'<a\b(?=[^>]*\bid="release-link")[^>]*>.*?</a>', page, re.S)
    require(badge is not None, "Homepage needs its release-link anchor.")
    old = badge.group()
    updated, count = re.subn(r'href="#versions/v\d+\.\d+\.\d+"', f'href="#versions/{version}"', old)
    require(count == 1, "The homepage badge needs one version detail link.")
    updated, count = re.subn(r'(?<=>)v\d+\.\d+\.\d+(?=<)', version, updated)
    require(count == 1, "The homepage badge needs a visible version number.")
    updated, count = re.subn(r'(aria-label="Version )v\d+\.\d+\.\d+', lambda m: m[1] + version, updated)
    require(count == 1, "The homepage badge needs its version in the accessible name.")
    if sync:
        page = page[:badge.start()] + updated + page[badge.end():]
        if page != source:
            home.write_text(page, encoding="utf-8")
    else:
        require(old == updated, "Homepage version badge is stale. Run --sync.")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--check", action="store_true", help="check without writing files (default)")
    options.add_argument("--sync", action="store_true", help="refresh the homepage badge and embedded release details")
    args = parser.parse_args()
    try:
        check(args.sync)
    except (ValueError, OSError, KeyError, IndexError) as error:
        parser.exit(1, f"{error}\n")
    print("Studio version and offline release details agree.")
