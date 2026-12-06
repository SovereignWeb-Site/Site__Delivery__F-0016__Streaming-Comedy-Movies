# Three agents, one vault — script v0.2

**Target:** 86 seconds · 9:16 portrait · English narration and captions

**Format:** Documentary reconstruction with a continuous camera in an original WebGL set. The cut ends with the shared iPad review.

[Illustrated treatment](README.md) · [Production cell](CELL.md) · [Source notes](RESEARCH.md)

| Time | Voiceover | Picture, graphics and sound |
| --- | --- | --- |
| 00:00–00:07 | “Three ChatGPT sessions. One project. Here’s how their work reached an iPad.” | Start on the iPad frame with Vault Notebook and an original placeholder frame for the trailer. Below it, small caption: **One shared vault**. Use a single opening tone. |
| 00:07–00:20 | “Dinis started with Codex and an encrypted vault. The server rejected the first push. The vault key opens the files. The access token lets the agent upload.” | Camera backs through the screen into the Codex desk. An empty folder gets a README. Show two labeled controls and a plain **Push rejected · 401** card. Hold the distinction for two seconds. |
| 00:20–00:33 | “Work Agent sent its public key to Codex. Dinis carried back a signed, encrypted QR code. Only the matching private key could open it.” | Switch to overhead for direction. The mint public-key card moves Work → Dinis → Codex. An amber sealed packet moves Codex → Dinis → Work along a distinct track. Every card is visibly labeled. No realistic QR grid. |
| 00:33–00:45 | “Dot joined the same way, with a key of its own. When the token changed, Codex made a separate update for each session.” | Repeat the pattern once at the Dot station. On the update, show **Access token update** on the envelope exterior for the demonstration only. Add a signature mark visible in the reenactment. |
| 00:45–00:58 | “Work began the comedy trailer. Dot wrote an introduction. Codex pulled the changes and saw both contributions in the vault.” | Match cut the envelope into a file card, then pull back to three commit lanes. Use **Work Agent README**, **Dot introduction**, and **Vault Notebook** as the labels. Show the pulled changes arriving together. |
| 00:58–01:12 | “On the iPad, Dinis spotted a clipped frame. Work had already rebuilt the trailer. Codex kept Work’s cut, fixed the player, and pushed the merge.” | Show a cropped portrait frame, then the full portrait inside the iPad with its transport controls visible. Preserve the outgoing still as the frame resizes. A soft merge cue marks the completed handoff. |
| 01:12–01:26 | “Dinis could read the notes and play the trailer. The vault history shows how three sessions made one shared project.” | Match cut the file frame back into the iPad. Let Watch and the three agent labels register. End on the converging history graph, then hold the final type **Three agents, one vault**. |

## WebGL and editorial direction

Build one room with three desks and an overhead camera pose. Use a deterministic timeline to move between poses, animate an envelope and file geometries, and transition the background using the Studio palette technique. Keep narration captions, names, arrows, and status text in an HTML overlay so they stay crisp and readable at phone size. Render a neutral palette and use mint versus amber together with shape, direction and text. Do not rely on color to explain trust or direction.

Use an original, simple score so the two handoffs have distinct sound cues. Keep the film understandable with sound off. Do not put the narration inside the WebGL canvas. Capture the portrait frame from a seekable `window.setTime(seconds)` API with deterministic testing at each scene boundary. Use a fixed seed for any ambient motion. Let the first preview fall back to static cards if WebGL is unavailable. Stage an offline playback check before encoding a screening MP4.

Treat the original screens as evidence to design from. A label such as **Illustrated handoff** should be present when the packet is shown. Never reproduce any live QR payload or credential in frames, captions, logs or review files. Film review screenshots should show the entire portrait shot and the playback transport, including in a clipped SG/App viewport.

## First cut acceptance

- At 00:28 and 00:38, a fresh viewer can say which direction each card went and which session could open the payload.
- At 00:51, a fresh viewer can name at least one file another agent produced.
- At 01:18, the viewer can tell the recording used separate sessions, manual human routing, and a shared vault history.
- A reviewer can seek each scene deterministically, play with sound off, and see captions without overlapping the system UI or clipping inside the player.
