"""Render Piper narration, aligned captions and a restrained original score."""
import array
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from piper_tts import PiperVoice, SynthesisConfig

DURATION = 86
RATE = 24000
SOURCE = Path(__file__).with_name("index.html")
STORY = re.compile(r'<script id="story" type="application/json">(.*?)</script>', re.S)
VOICE = "en_GB-jenny_dioco-medium.onnx"


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


def speak(voice, sentence, room, scratch):
    raw = scratch / "raw.wav"
    fit = scratch / "fit.wav"
    spoken = sentence.replace("Dinis", "Dee-neesh").replace("QR", "Q R")
    with wave.open(str(raw), "wb") as track:
        voice.synthesize_wav(spoken, track, syn_config=SynthesisConfig(length_scale=1.05))
    with wave.open(str(raw)) as track:
        length = track.getnframes() / track.getframerate()
    ratio = max(1.0, length / (room - .25))
    if ratio > 1.25:
        raise ValueError(f"Narration needs a longer slot: {sentence!r} ({ratio:.2f}×)")
    ffmpeg("-i", str(raw), "-af",
           f"atempo={ratio:.5f},highpass=f=80,acompressor=threshold=0.14:ratio=1.8:attack=12:release=130",
           "-ar", str(RATE), "-ac", "1", str(fit))
    with wave.open(str(fit)) as track:
        return array.array("h", track.readframes(track.getnframes()))


def add_score(samples, scenes, voice_ranges):
    notes = (110, 130.81, 146.83, 98, 110, 130.81, 164.81)
    voice_index = 0
    for index, scene in enumerate(scenes):
        start = round(scene["start"] * RATE)
        end = round((scenes[index + 1]["start"] if index + 1 < len(scenes) else DURATION) * RATE)
        frequency = notes[index]
        for sample in range(start, end):
            while voice_index < len(voice_ranges) and sample >= voice_ranges[voice_index][1]:
                voice_index += 1
            t = (sample - start) / RATE
            fade = min(1, t / .5, (end - sample) / (RATE * .75))
            duck = .23 if voice_index < len(voice_ranges) and sample >= voice_ranges[voice_index][0] else 1
            bed = math.sin(math.tau * frequency * t) + .20 * math.sin(math.tau * frequency * 1.5 * t)
            cue = math.sin(math.tau * frequency * 2 * t) * min(1, t * 28) * math.exp(-t * 5)
            level = samples[sample] + int(530 * fade * bed * duck + 380 * cue * duck)
            samples[sample] = max(-32768, min(32767, level))


def main(output):
    scenes = json.loads(STORY.search(SOURCE.read_text()).group(1))
    model = Path(os.environ.get("PIPER_MODEL", VOICE))
    voice = PiperVoice.load(model)
    samples = array.array("h", [0]) * (DURATION * RATE)
    voice_ranges = []
    with TemporaryDirectory(prefix="vault-narration-") as folder:
        scratch = Path(folder)
        for i, scene in enumerate(scenes):
            start = scene["start"]
            end = scenes[i + 1]["start"] if i + 1 < len(scenes) else DURATION
            weights = [len(line.split()) + 3 for line in scene["lines"]]
            cursor = start
            for sentence, weight in zip(scene["lines"], weights):
                room = (end - start) * weight / sum(weights)
                speech = speak(voice, sentence, room, scratch)
                offset = round((cursor + .16) * RATE)
                boundary = round((cursor + room) * RATE)
                if offset + len(speech) > boundary:
                    raise ValueError(f"Caption slot would truncate narration: {sentence!r}")
                samples[offset:offset + len(speech)] = speech
                voice_ranges.append((offset, offset + len(speech)))
                cursor += room

        add_score(samples, scenes, voice_ranges)
        mix = scratch / "mix.wav"
        with wave.open(str(mix), "wb") as track:
            track.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
            track.writeframes(samples.tobytes())
        ffmpeg("-i", str(mix), "-af", "loudnorm=I=-17:TP=-2:LRA=8", "-ar", str(RATE), output)


if __name__ == "__main__":
    main(sys.argv[1])
