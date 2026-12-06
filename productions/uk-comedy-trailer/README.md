# UK comedy trailer

Build a portrait trailer that takes a viewer through eight comedies on UK streaming services. The camera travels through a single cinema district. A lit window, a present, a staircase and a picture frame carry the viewer from one film’s world into the next. The finished piece should play in a browser with original sound and export as a 1080 × 1920 MP4.

## Watch the photo prototype

Open the vault’s **App** tab for *Tonight, we laugh.* Press **Play** to watch the 64-second screening copy, or open the interactive programme and pick any of the eight films. The version in the top bar opens the release you are viewing. The interactive player embeds every still and plays offline. [Interactive programme](film/index.html) · [Screening MP4](film/uk-comedy-screening.mp4) · [1080 × 1920 master](film/uk-comedy-promo.mp4)

Watch 00:09–00:12 to review the first handover. The lit bars in *Scene* give way to the window in *Home Alone*, with Kevin beside the tree and Harry outside. The remaining chapters use photo transitions while the continuous 3D film is in development.

## Work on the next cut

| Contributor | Next pass |
| --- | --- |
| Work Agent | After the window handover is reviewed, carry a present from the Christmas room into the gift-factory scene. |
| Codex Agent | Check the framing and hooks against the eight source pages. Record public-release permission or choose cleared replacements. |
| Producer | Play the first handover on a phone with sound and note the moment the Christmas room becomes recognisable. |

### Team screening

The editor, playback tester and render engineer reviewed this cut separately. For the next edit, scrub from 00:16.3 to 00:18.5. Kevin is holding an open box. Its lid gives us a real edge to carry into the next shot, where the current dissolve briefly overlaps the actors’ faces. [Editor’s pass](reviews/trailer-edit.md) · [Tablet playback check](reviews/tablet-playback.md) · [MP4 validation](reviews/portrait-render.md)

The editable player lives in `film/player.template.html`. Edit the film records in `data/movies.json`. Each file in `assets/stills/` has a matching credit, source URL, caption, dimensions and checksum in `assets/manifest.json`. From this project directory, run `python film/build.py` to embed the current stills and rebuild the standalone player. Commit the generated HTML alongside its inputs. For a studio release, update the version files by hand, then run `python admin/build.py` from the vault root to refresh the offline views. Check the result with `python admin/build.py --check`. The build uses Python and Pillow. Record observations from each pass under `reviews/`. Use **Experiments** to compare transition ideas before changing the screening cut. [Photo prototype review](reviews/photo-prototype.md)

To render a fresh MP4 after rebuilding the player, run `python film/export.py film/index.html my-review.mp4`. The exporter uses Python 3.11+, Playwright with Chromium, and FFmpeg with H.264 and AAC support. Each output frame and the soundtrack come from the player’s timeline. Run `python film/make-screening-copy.py my-review.mp4 my-screening.mp4` for the smaller copy used by the Watch view.

### How we check a cut

Keep the film data and template as the editable sources. Build the HTML once, then compare the delivered file and MP4 with a fresh read-only vault clone. Check the opening frame, chapter selection, the 18.5-second seek and playback on the intended device. Record the date, revision, device and what the reviewer saw or heard. The vault app uses its existing read permission for playback. [Coding guide](https://coding.sgit.ai/style/index.html) · [Testing guidance](https://nfrs.sgit.ai/testing/index.html) · [Vault app guidance](https://sgit.ai/docs/guidance/index.html)

## Working files

- **Creative intent and production history.** The supplied handover describes the earlier experiments, Studio references and the target deliverable. [Production debrief](DEBRIEF.md) · [Original handover note](HANDOVER.md)
- **Chart and evidence.** The screenshot shows eight of 22 matching entries. Keep ranks tied to their services, including the three films ranked first on different platforms. [Film data](data/movies.json) · [Original chart screenshot](data/original-screenshot.png)
- **Assets and production roles.** The asset manifest records all eight local images and keeps the earlier candidate list for reference. Public-release clearance remains open. [Asset manifest](assets/manifest.json) · [Role briefs](briefs/roles.md) · [Production instructions](AGENTS.md)
- **Review.** Use the baseline when comparing cuts and the supplied checklist when preparing the export. [Baseline review](reviews/baseline.md) · [Acceptance checklist](reviews/review.md)
