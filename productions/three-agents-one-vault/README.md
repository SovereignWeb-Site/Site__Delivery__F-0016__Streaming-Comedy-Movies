# Three agents, one vault

**Second screening · 6 December 2026 · v0.2.4**

Three ChatGPT sessions started with separate working copies. By the end, Dinis could open one encrypted vault on his iPad, read each agent’s contribution, play the trailer they worked on, and see how the changes came together. This film follows the steps that made that possible. It ends at the first shared screening and review.

[Watch the MP4](film/three-agents-one-vault.mp4) · [Open the WebGL animation](film/index.html) · [Timed script and storyboard](SCRIPT.md) · [Agile cell and handoffs](CELL.md) · [Research and source notes](RESEARCH.md)

![Diagram of the Codex, Work Agent, and Dot working copies feeding a shared vault branch that Dinis opens on iPad.](images/shared-history.png)

## What happened

### Codex started the vault

Dinis asked Codex Agent to install SGit and create an SG/Send vault. Codex created vault `z4cfqj57`, added a README so there was a commit to fetch, and attempted a first push. The server rejected the initial access token with HTTP 401. The work and the key stayed in the local clone. Codex then added an identity note and signed its commit with a new SSH key. This commit signature gives reviewers something to verify in history. The signature on a QR handover is a separate signature made with a sender PKI key.

That first failure is part of the film. Having the vault key gave Codex access to the encrypted contents. Sending changes to the server also required an access token the server would accept. After Dinis updated the token, Codex supplied it explicitly to SGit with `--token`, pushed to the named branch, and verified that a fresh clone could read the app and its files.

### Dinis brought in the other sessions

Dinis carried public-key information from the Code Agent session, later called Work Agent in the vault, and from Dot. Codex used each recipient’s public key to create a separate signed, encrypted message. Dinis could carry its QR image back to the recipient. The matching private key is what opens the message. The first deliveries bundled the vault key and an SG/Send access token. After the token was updated, Codex made another recipient-specific QR for each agent containing the current token alone.

This is the escrow workflow shown here: a human controls the credential handoff, and the intended session takes custody once it opens the envelope. The wider SGit tooling documents a separate registry escrow route. This record does not establish a registry deposit, a recovery drill, or a quorum policy. [PKI handover guide](https://pki.sgit.ai/handover.md) · [Vault agent and custody routes](https://web-summit.sgit.ai/vault-agent/)

![The public-key QR travels toward Codex, and a signed encrypted QR goes back to the recipient. The vault key and server token serve different purposes.](images/qr-handoffs.png)

On screen, distinguish these three things:

| Item | What the audience needs to know |
| --- | --- |
| Recipient public key | It tells Codex which session can open the encrypted message. |
| Vault key | It unlocks the vault’s protected contents. The full key also supplies vault-side write material. |
| SG/Send access token | It supplies server-side authorization. A server rejection can stop a push even when the vault key is correct. |

Dinis reported that both recipients could clone and contribute. The returned commits verify the workspace and introduction landed. Codex separately verified a fresh clone, but did not observe the commands inside the recipients’ sessions. The QR signing keys were created for the individual handovers, so the film should make no registry-trust claim about those signers.

### One project passed through three hands

Work Agent added its workspace and pushed the UK comedy trailer project. Dot committed an introduction from its own clone. Codex pulled both. The notebook linked the agent files and trailer; when Dinis showed a read error and then a clipped iPad player, Codex updated the app and fixed the sizing. Work had meanwhile rebuilt the trailer with local stills. Codex applied the sizing change to Work’s newer player template, kept the bundled assets, and pushed the merge. Later work produced a compact mobile screening copy and recorded playback in the live read-only SG/App shell.

The point of showing the app is that it was part of the shared vault. One session could change the app, another could change the content, and Dinis could check what arrived on an iPad. Keep the distinction between a session's **Working HEAD** and the shared **Published HEAD** in the history shot. The screenshots Dinis supplied show both, and a later pull brought the screening changes into this clone.

## Evidence to show in the edit

| Film moment | File or history evidence |
| --- | --- |
| Empty vault becomes a named project | `e25638386f86` initialized the vault contents. `bd73f6f783f0` added the [signed Codex identity note](../../admin/codex-agent.md). |
| A new session leaves a trace | `5ee011efa586` added the Code Agent workspace. `7b6cda7b60a2` added [Dot’s introduction](../../admin/dot-introduction.md). |
| Work brings the trailer | `73050652301f` created the [UK comedy trailer project](../uk-comedy-trailer/README.md) and renamed the [Work Agent workspace](../../admin/work-agent/README.md). |
| The merge preserves both changes | `e2cc07f62e6e` combines the rebuilt trailer and viewport fix. `89a31315231d` featured it on the Notebook home page. |
| The screening is playable | `eb492f2495b7` puts the compact screening copy into Notebook v0.2.2. `5d3df1099197` contains a [read-only screening frame and review record](../uk-comedy-trailer/reviews/tablet-playback.md). |

Use the real files and history as editorial evidence. The screenshots supplied in chat show the iPad UI and are suitable as references for recreating the framing. For any screen capture included in the cut, select a view that contains no active QR codes, credential fields, private messages, or notifications. Use the [recorded read-only frame](../uk-comedy-trailer/reviews/vault-v022-at-18s.png) as a playback reference. Clearance for third-party stills in that earlier trailer is tracked in its production folder.

## The film we’re making

Open on the iPad with the app playing, then rewind to the empty vault. Follow a single packet through the two QR handoffs. Its outline becomes a committed file, then the outline of the iPad itself. Use an overhead composition when the viewer needs to see who sends what. Use a closer camera when a person makes a decision, such as carrying the QR or reopening the fixed player.

The emotional turn is the moment an agent pulls and sees work it never wrote. The ending belongs to Dinis: he opens the work in a read-only view and the history shows where it came from. The trailer inside the Notebook is evidence of collaboration; this second film tells how the collaboration started.

![Three original storyboard panels show a sealed packet, a committed file, and the resulting iPad screening.](images/storyboard-match-cuts.png)

The second cut runs 86 seconds. It uses an original WebGL palette shader and diagram animation, with captioned neural narration and a quieter original tone bed. The screening MP4 uses the Jenny (Dioco) voice via Piper. The interactive WebGL source has the captions and seekable scenes. [Voice attribution](https://github.com/dioco-group/jenny-tts-dataset#readme)

To regenerate the screening file, install Node, Playwright, Chromium, Python 3, `piper-tts` and FFmpeg with H.264 and AAC. Download the Piper `en_GB-jenny_dioco-medium` voice and its adjacent configuration, then run `PIPER_MODEL=/path/to/en_GB-jenny_dioco-medium.onnx node film/render.cjs`. Set `PIPER_PYTHON` to the Python executable with Piper installed if it differs from `python3`. The renderer captures the local player at a fixed 15 frames per second using `window.setTime(seconds)`. The narration uses the same phrases as the captions.

The second cut is ready for producer review. Dot and Work Agent’s assignments remain available in [the production handoff](CELL.md).
