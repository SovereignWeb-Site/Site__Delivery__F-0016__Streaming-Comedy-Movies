# Portrait MP4 render review

Rendered and checked on 6 December 2026 from the self-contained browser prototype. Chromium rendered the player at 1,536 timestamps with external HTTP and HTTPS requests blocked. The soundtrack uses the player’s own score scheduler through the Web Audio offline renderer.

| Check | Result |
| --- | --- |
| Video | 1080 × 1920, 24 fps, H.264, YUV 4:2:0, 64.000 seconds |
| Audio | Stereo AAC, 48 kHz, 64.000 seconds |
| File size | 12,121,568 bytes |
| MP4 SHA-256 | `db6f90516069f5d6a8823200ebd79064e3cffeeb22a1aad2ac45c5fe20dcd638` |
| Rendered HTML SHA-256 | `abfe2945243896f8feae52b945f032f8fe44103fb320de432a00e251452239aa` |

FFmpeg decoded both streams end to end without errors. Frames sampled from the MP4 show the opener, all eight film images and titles, and the closing montage. At 10.3 seconds Kevin and the Christmas tree are visible through the expanding window between *Scene* and *Home Alone*. Playback controls sit outside the recorded frame. The decoded AAC contains signal in each of the 64 one-second intervals. Listening quality on a physical device still needs review.

The responsive interactive file delivered with the Notebook has SHA-256 `358ba1ee2d20c5029ae3d9631a728a274fd842245473d6530aa241035d03df50`. At 1080 × 1920, all eight chapter samples and both tested handovers matched the source export pixel for pixel. In the opening and closing samples, the largest difference was one 8-bit colour level. The full 64-second score had the same cue times, with sample differences of at most one 16-bit PCM step.

## Mobile screening encode

The vault's ordinary file endpoint returned HTTP 502 for the 12 MB encrypted master during the 6 December screening. The full-resolution file retrieved by SGit passed its checksum. The Watch view in v0.2.2 uses a separate encode from that master. Its 1,933,352 bytes contain 1,536 H.264 frames at 540 × 960 and 48 kHz stereo AAC. Both streams are 64 seconds long and decoded from start to finish. The screening file's SHA-256 is `aade101f7c040277add416410839d6eab160225158c94e12a26731c852692509`.
