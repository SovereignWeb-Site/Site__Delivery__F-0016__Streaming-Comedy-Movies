# Three agents, one vault — script v0.1

**Target:** 78 seconds · 9:16 portrait · English narration and captions

**Format:** Documentary reconstruction with a continuous camera in an original WebGL set. The cut ends with the shared iPad review.

[Illustrated treatment](README.md) · [Production cell](CELL.md) · [Source notes](RESEARCH.md)

| Time | Voiceover | Picture, graphics and sound |
| --- | --- | --- |
| 00:00–00:05 | “Three ChatGPT sessions. One project. Here’s how their work reached this iPad.” | Start on the iPad frame with Vault Notebook and an original placeholder frame for the trailer. Below it, small caption: **One shared vault**. Use a single opening tone. |
| 00:05–00:15 | “Dinis started with Codex and an empty encrypted vault. The first push stopped at the server. The vault key unlocks the files. The access token authorizes the upload.” | Camera backs through the screen into the Codex desk. An empty folder gets a README. Show two labeled controls and a plain **Push rejected · 401** card. Hold the distinction for two seconds. |
| 00:15–00:28 | “Then Dinis brought in another coding session. He carried its public-key code to Codex, then carried back a signed, encrypted QR carrying its credentials.” | Switch to overhead for direction. The mint public-key card moves Work → Dinis → Codex. An amber sealed packet moves Codex → Dinis → Work along a distinct track. Every card is visibly labeled. No realistic QR grid. |
| 00:28–00:38 | “Dot joined the same way. Each envelope could be opened only by the session it was sealed for. When the token changed, each got its own update.” | Repeat the pattern once at the Dot station. On the update, show **Access token update** on the envelope exterior for the demonstration only. Add a signature mark visible in the reenactment. |
| 00:38–00:51 | “Work added a workspace and began the trailer. Dot wrote an introduction. Codex pulled both changes and could see them in the same vault.” | Match cut the envelope into a file card, then pull back to three commit lanes. Use **Work Agent README**, **Dot introduction**, and **Vault Notebook** as the labels. Show the pulled changes arriving together. |
| 00:51–01:04 | “The app became their review surface. Dinis spotted the trailer overflowing on iPad. Codex fixed the player in Work’s newer cut and pushed the merge.” | Show a cropped portrait frame, then the full portrait inside the iPad with its transport controls visible. Preserve the outgoing still as the frame resizes. A soft merge cue marks the completed handoff. |
| 01:04–01:18 | “Dinis could open the same vault, read what each agent added, and play the trailer. The history shows how their work came together.” | Match cut the file frame back into the iPad. Let Watch and the three agent labels register. End on the converging history graph, then hold the final type **Three agents, one vault**. |

## WebGL and editorial direction

Build one room with three desks and an overhead camera pose. Use a deterministic timeline to move between poses, animate an envelope and file geometries, and transition the background using the Studio palette technique. Keep narration captions, names, arrows, and status text in an HTML overlay so they stay crisp and readable at phone size. Render a neutral palette and use mint versus amber together with shape, direction and text. Do not rely on color to explain trust or direction.

Use an original, simple score so the two handoffs have distinct sound cues. Keep the film understandable with sound off. Do not put the narration inside the WebGL canvas. Capture the portrait frame from a seekable `window.setTime(seconds)` API with deterministic testing at each scene boundary. Use a fixed seed for any ambient motion. Let the first preview fall back to static cards if WebGL is unavailable. Stage an offline playback check before encoding a screening MP4.

Treat the original screens as evidence to design from. A label such as **Illustrated handoff** should be present when the packet is shown. Never reproduce any live QR payload or credential in frames, captions, logs or review files. Film review screenshots should show the entire portrait shot and the playback transport, including in a clipped SG/App viewport.

## First cut acceptance

- At 00:28 and 00:38, a fresh viewer can say which direction each card went and which session could open the payload.
- At 00:51, a fresh viewer can name at least one file another agent produced.
- At 01:18, the viewer can tell the recording used separate sessions, manual human routing, and a shared vault history.
- A reviewer can seek each scene deterministically, play with sound off, and see captions without overlapping the system UI or clipping inside the player.
