# UK comedy promo playback check

Opened the revised tablet layout in `productions/uk-comedy-trailer/film/index.html` in Chromium with a touch-enabled 1180 × 820 landscape viewport and networking disabled.

| Check | Observed result |
| --- | --- |
| Opening frame | All eight embedded JPEGs decoded, with natural widths from 1,024 to 1,600 pixels. The player reported “8 of 8”. |
| Programme | Eight film buttons appeared. Selecting each button displayed its scene and hook. |
| Seek to 18.5 seconds | The player showed *The Man with the Bag* and “Someone stole Santa’s bag. He knows just the thief to call.” |
| Transport and sound | Play advanced the timeline, pause stopped it, and replay restarted it. Turning sound on started the Web Audio score. |
| Tablet fit | The complete portrait frame fit between y=79 and y=733. The seek bar ended at y=765 and both play and sound buttons ended at y=808, leaving 12 pixels below them. All were visible before scrolling. |
| Offline loading | The page made zero HTTP requests, raised zero uncaught errors and fit the viewport width. |

The supplied Vault Notebook screenshot shows the earlier four-photo player running at 18.5 seconds. The ChatGPT preview shows an empty stage and programme at zero. That still image alone cannot establish the cause.

For an iPad check, open the eight-image player in the vault, look for “8 of 8”, then seek to 18.5 seconds and compare the title and hook above. This run covered local Chromium playback. Playback inside the installed iPad vault client and audible output from its speakers still need a device check.

## Vault Notebook v0.2.2 screening on 6 December 2026

The final playback test used release commit `obj-cas-imm-eb492f2495b7`. A fresh read-only clone matched all 43 working files and all eight source-image checksums. The ordinary vault endpoint returned HTTP 200 for all 1,933,380 encrypted bytes of the compact MP4.

Two Chromium sessions opened the Notebook. One used SG/App's official app shell and permission bridge. The other used SGit's official minimal embed. Both loaded the encrypted screening file from the live vault through a local relay, compared it with the freshly cloned bytes and played it with audio enabled. At 18.5 seconds both showed *The Man with the Bag*, chapter 3 of 8. The native video reported 540 × 960 and a duration of 64 seconds. [See v0.2.2 playing in the SG/App shell](vault-v022-at-18s.png).

The producer's remaining device check is to open **App → Watch promo** on iPad, confirm **v0.2.2** in the upper right and listen to the transition into the third film.

## Vault Notebook v0.2.1 screening on 6 December 2026

The release under test was `obj-cas-imm-dee7baa8b656`. A fresh read-only clone of vault `z4cfqj57` returned the same 39 working files as the producer checkout, including all eight source stills, each verified against its recorded checksum. The retrieved MP4 matched the validated 12,121,568-byte render. SHA-256 was `db6f90516069f5d6a8823200ebd79064e3cffeeb22a1aad2ac45c5fe20dcd638`.

Using the official SGit read-only embed in Chromium, we mounted the release's encrypted objects from that clone on loopback and pressed Play. The portrait video advanced with audio enabled. At 18.5 seconds, the screen showed *The Man with the Bag*, chapter 3 of 8, and the 64-second native video timeline. [See the captured Vault Notebook frame](vault-player-at-18s.png). The iPad app and its speaker output still need a device check.
