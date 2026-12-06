"""Render the self-contained UK comedy trailer using its own player and score.

Requires Python 3.11+, Playwright with Chromium, and ffmpeg with libx264 and AAC.
Run: python export.py index.html trailer.mp4
"""
import argparse
import asyncio
import base64
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.async_api import async_playwright


AUDIO_SCRIPT = """
async duration => {
  const context = new OfflineAudioContext(2, Math.round(duration * 48000), 48000);
  await window.promoExport.scheduleAudio(context);
  const audio = await context.startRendering();
  const channels = audio.numberOfChannels;
  const wav = new Uint8Array(44 + audio.length * channels * 2);
  const header = new DataView(wav.buffer);
  function writeTag(offset, name) {
    for (let n = 0; n < name.length; n++) header.setUint8(offset + n, name.charCodeAt(n));
  }
  writeTag(0, "RIFF");
  header.setUint32(4, wav.length - 8, true);
  writeTag(8, "WAVE");
  writeTag(12, "fmt ");
  header.setUint32(16, 16, true);
  header.setUint16(20, 1, true);
  header.setUint16(22, channels, true);
  header.setUint32(24, audio.sampleRate, true);
  header.setUint32(28, audio.sampleRate * channels * 2, true);
  header.setUint16(32, channels * 2, true);
  header.setUint16(34, 16, true);
  writeTag(36, "data");
  header.setUint32(40, wav.length - 44, true);

  const samples = Array.from({length: channels}, (_, i) => audio.getChannelData(i));
  let offset = 44, peak = 0;
  for (let frame = 0; frame < audio.length; frame++) {
    for (const channel of samples) {
      const sample = Math.max(-1, Math.min(1, channel[frame]));
      peak = Math.max(peak, Math.abs(sample));
      header.setInt16(offset, Math.round(sample * (sample < 0 ? 32768 : 32767)), true);
      offset += 2;
    }
  }
  window.__wav = wav;
  return {length: wav.length, peak};
}
"""


async def open_player(browser, source):
    page = await browser.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=1)
    external_requests = []
    page_errors = []
    page.on("pageerror", lambda error: page_errors.append(str(error)))

    async def block_external(route):
        external_requests.append(route.request.url.split("?")[0])
        await route.abort()

    await page.route("http://**/*", block_external)
    await page.route("https://**/*", block_external)
    await page.goto(source.as_uri() + "?export=1")
    await page.wait_for_function("window.promoExport?.frame", timeout=10000)
    await page.evaluate("""async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].filter(im => im.getAttribute("src")).map(im => im.decode()));
    }""")
    if external_requests or page_errors:
        raise RuntimeError(f"Player failed its offline check: {external_requests + page_errors}")
    return page


async def render_segment(browser, source, frame_dir, start, end, fps, width):
    page = await open_player(browser, source)
    capture = await page.context.new_cdp_session(page)
    clip = await page.evaluate("""() => {
      const r = window.promoExport.frame.getBoundingClientRect();
      return {x: r.x + scrollX, y: r.y + scrollY, width: r.width, height: r.height};
    }""")
    if abs(clip["width"] / clip["height"] - 9 / 16) > 0.001:
        raise ValueError("The player export frame must be portrait 9:16")
    clip["scale"] = width / clip["width"]
    try:
        for n in range(start, end):
            await page.evaluate("t => window.promoExport.seek(t)", n / fps)
            frame = await capture.send("Page.captureScreenshot", {
                "format": "jpeg", "quality": 90, "optimizeForSpeed": True,
                "fromSurface": True, "captureBeyondViewport": True, "clip": clip,
            })
            (frame_dir / f"{n:05}.jpg").write_bytes(base64.b64decode(frame["data"]))
    finally:
        await page.close()
    print(f"Captured frames {start} to {end - 1}.", flush=True)


async def render_sound(page, duration, output):
    data = await page.evaluate(AUDIO_SCRIPT, duration)
    if data["peak"] <= 0.001:
        raise RuntimeError("The player exported a silent score")
    with output.open("xb") as stream:
        for offset in range(0, data["length"], 256 * 1024):
            encoded = await page.evaluate("""offset => {
              const bytes = window.__wav.subarray(offset, offset + 256 * 1024);
              let text = "";
              for (let i = 0; i < bytes.length; i += 8192) {
                text += String.fromCharCode(...bytes.subarray(i, i + 8192));
              }
              return btoa(text);
            }""", offset)
            stream.write(base64.b64decode(encoded))


async def export(args):
    source = args.html.resolve(strict=True)
    output = args.output.resolve()
    if output.exists():
        raise FileExistsError(f"Output already exists: {output}")
    if output.suffix.lower() != ".mp4":
        raise ValueError("Use an .mp4 filename for the output")
    if not output.parent.is_dir():
        raise NotADirectoryError(f"Output folder does not exist: {output.parent}")
    encoder = shutil.which("ffmpeg")
    if not encoder:
        raise RuntimeError("ffmpeg was not found on PATH")
    launch = {"executable_path": str(args.chromium.resolve(strict=True))} if args.chromium else {}
    with TemporaryDirectory(prefix="trailer-render-", dir=output.parent) as temp:
        work = Path(temp)
        wav = work / "score.wav"
        intermediate = work / "encoded.mp4"
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch(**launch)
            try:
                score_page = await open_player(browser, source)
                duration = await score_page.evaluate("window.promoExport.duration")
                frame_count = round(duration * args.fps)
                workers = min(args.jobs, frame_count)
                if workers < 1:
                    raise ValueError("The player has no frames to export")
                print(f"Rendering {frame_count} frames and the player score.", flush=True)
                async with asyncio.TaskGroup() as jobs:
                    jobs.create_task(render_sound(score_page, duration, wav))
                    for worker in range(workers):
                        first = frame_count * worker // workers
                        last = frame_count * (worker + 1) // workers
                        jobs.create_task(render_segment(browser, source, work, first, last, args.fps, args.width))
            finally:
                await browser.close()

        subprocess.run([
            encoder, "-hide_banner", "-loglevel", "error", "-n",
            "-framerate", str(args.fps), "-i", str(work / "%05d.jpg"), "-i", str(wav),
            "-map", "0:v:0", "-map", "1:a:0", "-t", str(duration),
            "-c:v", "libx264", "-preset", "fast", "-crf", "22", "-pix_fmt", "yuv420p",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,setsar=1",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(intermediate),
        ], check=True)
        # Publish exclusively after the encoder has closed a complete MP4.
        # The temporary file is on the same filesystem as the destination.
        try:
            os.link(intermediate, output)
        except FileExistsError:
            raise
        except OSError:
            # Some removable and network filesystems do not support hard links.
            with output.open("xb") as destination:
                try:
                    with intermediate.open("rb") as encoded:
                        shutil.copyfileobj(encoded, destination)
                except BaseException:
                    destination.close()
                    output.unlink()
                    raise
    print(f"Wrote {output}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Built standalone prototype HTML")
    parser.add_argument("output", type=Path, help="New MP4 path")
    parser.add_argument("--chromium", type=Path, help="Optional path to an existing Chromium executable")
    parser.add_argument("--width", type=int, choices=[540, 720, 1080], default=1080)
    parser.add_argument("--fps", type=int, choices=[24, 25, 30], default=24)
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=2)
    asyncio.run(export(parser.parse_args()))
