# Photo prototype review

The player includes a photograph or original studio artwork for every film. Eight separate JPEGs are also available for editing. The build checks their SHA-256 hashes and embeds the image bytes in the HTML. A browser can open the file directly from disk. The source and release status for each image are recorded in the [asset manifest](../assets/manifest.json).

## Picture and timing

The opening montage runs four seconds. Each film has seven seconds for its still, hook, streaming service and service-specific chart rank. The last four seconds return to the montage. The first handover uses an expanding window aperture. At 00:09.2 the *Scene* corridor fills the picture area. At 00:10.1 Kevin is visible through the window and the corridor is still visible outside the frame. At 00:12 *Home Alone* occupies the picture area. The later handovers dissolve between the full-width compositions. [View five frames from the first handover](window-transition.jpg)

We checked the camera clock against the Studio’s earlier player and frame export implementation. In this cut, playback, chapter seeking and export use the same timeline. [Earlier Studio player](https://github.com/SovereignWebsite/Site__Agent__Studio/blob/f5e69d53c2e6ce3e85dec5e914e3d5718c3f7537/site/productions/how-this-was-made/source/how-it-works.html.txt) · [Earlier Studio frame exporter](https://github.com/SovereignWebsite/Site__Agent__Studio/blob/f5e69d53c2e6ce3e85dec5e914e3d5718c3f7537/site/productions/how-this-was-made/source/render.cjs)

## Offline browser check

Opened the standalone HTML in Chromium at a 390 × 844 viewport with network access disabled. All eight distinct embedded images decoded. Seeking to each chapter showed the matching picture and title, including both people in the *Gallerist* still and Woody, Buzz and Lilypad in *Toy Story 5*. Replay restarted the timeline, the pause control stopped playback and the sound control enabled the score. The browser made zero external network requests and reported no script errors.

The source images are distributor or platform publicity materials collected for this private prototype. The image for *The Man with the Bag* is a cast publicity portrait. Public-release permission and a listening review on a physical phone are still open.
