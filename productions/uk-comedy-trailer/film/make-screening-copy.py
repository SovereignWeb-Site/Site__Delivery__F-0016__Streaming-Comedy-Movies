"""Encode the compact 540 × 960 MP4 used by the vault's Watch promo view."""

import argparse
import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Portrait master with a soundtrack")
    parser.add_argument("destination", type=Path, help="New screening MP4")
    args = parser.parse_args()
    if args.destination.exists():
        parser.error("The destination already exists.")

    with TemporaryDirectory(dir=args.destination.parent) as temp:
        common = [
            "ffmpeg", "-v", "error", "-nostdin", "-i", str(args.source),
            "-map", "0:v:0", "-vf", "scale=540:960:flags=lanczos,setsar=1",
            "-r", "24", "-c:v", "libx264", "-preset", "slow", "-threads", "4",
            "-b:v", "185k", "-pix_fmt", "yuv420p", "-passlogfile", str(Path(temp) / "x264"),
        ]
        subprocess.run([*common, "-pass", "1", "-an", "-f", "null", "-"], check=True)
        encoded = Path(temp) / "screening.mp4"
        subprocess.run([
            *common, "-pass", "2", "-map", "0:a:0", "-c:a", "aac", "-b:a", "56k",
            "-ar", "48000", "-map_metadata", "-1", "-movflags", "+faststart", "-n", str(encoded),
        ], check=True)
        os.link(encoded, args.destination)


if __name__ == "__main__":
    main()
