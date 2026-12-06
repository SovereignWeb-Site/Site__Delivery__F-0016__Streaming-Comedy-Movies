// Node.js + Playwright, Chromium, Python 3 and FFmpeg (libx264, AAC), Piper and Jenny (Dioco) voice files.
const { mkdtempSync, readFileSync, rmSync } = require('node:fs');
const { join } = require('node:path');
const { tmpdir } = require('node:os');
const { spawn, execFileSync } = require('node:child_process');
const { once } = require('node:events');
const { chromium } = require('playwright');

const fps = 15;
const duration = 86;
const scratch = mkdtempSync(join(tmpdir(), 'three-agents-render-'));
const soundtrack = join(scratch, 'soundtrack.wav');
const output = process.argv[2] || join(__dirname, 'three-agents-one-vault.mp4');

async function render() {
  execFileSync(process.env.PIPER_PYTHON || 'python3', [join(__dirname, 'soundtrack.py'), soundtrack], { stdio: 'inherit' });
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM || '/usr/bin/chromium',
    args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'],
  });
  try {
    const page = await browser.newPage({ viewport: { width: 540, height: 960 } });
    await page.setContent(readFileSync(join(__dirname, 'index.html'), 'utf8'));
    const initial = await page.evaluate(() => window.setTime(0));
    if (!initial.webgl) throw new Error('WebGL context is unavailable for export');
    const ffmpeg = spawn('ffmpeg', [
      '-y', '-hide_banner', '-loglevel', 'error',
      '-framerate', String(fps), '-f', 'image2pipe', '-vcodec', 'mjpeg', '-i', 'pipe:0',
      '-i', soundtrack, '-c:v', 'libx264', '-preset', 'fast', '-crf', '24', '-maxrate', '230k', '-bufsize', '460k',
      '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '80k', '-movflags', '+faststart', output,
    ], { stdio: ['pipe', 'ignore', 'inherit'] });
    const finished = once(ffmpeg, 'exit');
    try {
      for (let frame = 0; frame < fps * duration; frame += 10) {
        const jpeg = await page.evaluate(({ frame, fps, duration }) => {
          const canvas = document.getElementById('frame');
          return Array.from({ length: Math.min(10, fps * duration - frame) }, (_, i) => {
            window.setTime((frame + i) / fps);
            return canvas.toDataURL('image/jpeg', .94).split(',')[1];
          });
        }, { frame, fps, duration });
        for (const encoded of jpeg) {
          if (!ffmpeg.stdin.write(Buffer.from(encoded, 'base64'))) await once(ffmpeg.stdin, 'drain');
        }
        if (frame % 150 === 0) console.log('Rendered ' + Math.round(frame / fps) + 's');
      }
      ffmpeg.stdin.end();
      const [code] = await finished;
      if (code !== 0) throw new Error('FFmpeg failed with exit ' + code);
    } catch (error) {
      ffmpeg.kill();
      throw error;
    }
  } finally {
    await browser.close();
  }
}

render().catch(error => { console.error(error); process.exitCode = 1; }).finally(() => {
  rmSync(scratch, { recursive: true, force: true });
});
