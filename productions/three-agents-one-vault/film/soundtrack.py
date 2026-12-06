"""Generate the caption-aligned synthetic narration and original tone bed."""
import array
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

DURATION = 78
RATE = 24000
SOURCE = Path(__file__).with_name("index.html")
STORY = re.compile(r'<script id="story" type="application/json">(.*?)</script>', re.S)


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


def speak(sentence, room, scratch):
    text_path = scratch / "line.txt"
    text_path.write_text(sentence)
    raw = scratch / "raw.wav"
    fit = scratch / "fit.wav"
    ffmpeg("-f", "lavfi", "-i", f"flite=textfile={text_path}:voice=slt",
           "-ar", str(RATE), "-ac", "1", str(raw))
    with wave.open(str(raw)) as track:
        length = track.getnframes() / RATE
    ratio = max(0.92, length / max(0.7, room - 0.20))
    ffmpeg("-i", str(raw), "-af", f"atempo={ratio:.5f},highpass=f=95,volume=1.20",
           "-ar", str(RATE), "-ac", "1", str(fit))
    with wave.open(str(fit)) as track:
        return array.array("h", track.readframes(round(room * RATE)))


def main(output):
    scenes = json.loads(STORY.search(SOURCE.read_text()).group(1))
    samples = array.array("h", [0]) * (DURATION * RATE)
    with TemporaryDirectory(prefix="vault-narration-") as folder:
        scratch = Path(folder)
        for i, scene in enumerate(scenes):
            start = scene["start"]
            end = scenes[i + 1]["start"] if i + 1 < len(scenes) else DURATION
            total = sum(len(line.split()) for line in scene["lines"])
            cursor = start
            for sentence in scene["lines"]:
                room = (end - start) * len(sentence.split()) / total
                speech = speak(sentence, room, scratch)
                offset = round((cursor + .08) * RATE)
                for j, value in enumerate(speech[:max(0, len(samples) - offset)]):
                    samples[offset + j] = value
                cursor += room

    notes = (110, 130.81, 146.83, 98, 110, 130.81, 164.81)
    for i, scene in enumerate(scenes):
        start = round(scene["start"] * RATE)
        end = round((scenes[i + 1]["start"] if i + 1 < len(scenes) else DURATION) * RATE)
        freq = notes[i]
        for j in range(start, end):
            t = (j - start) / RATE
            fade = min(1, t * 2, (end - j) / (RATE * .65))
            tone = math.sin(math.tau * freq * t) + .28 * math.sin(math.tau * freq * 1.5 * t)
            cue = math.sin(math.tau * freq * 4 * t) * math.exp(-t * 6)
            level = 240 if abs(samples[j]) > 240 else 500
            samples[j] = max(-32768, min(32767, samples[j] + int(level * tone * fade + 220 * cue)))

    with wave.open(output, "wb") as track:
        track.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        track.writeframes(samples.tobytes())


if __name__ == "__main__":
    main(sys.argv[1])
