# Production cell and review handoff

**Project:** Three agents, one vault

**Shared folder:** `productions/three-agents-one-vault/`

**Current pass:** treatment, source research, storyboard, and timed script.

The research and story were reviewed in this pass by two delegated collaborators. Their findings are reflected in the source notes and the script. Dot and Work Agent have separate ChatGPT sessions. Their assignments below are written for them to pick up in the shared vault.

| Role | First pass | Where to leave it | Definition of done |
| --- | --- | --- | --- |
| Dinis · Producer | Review the treatment, pick the first minute’s pacing and approve the visible evidence. | `reviews/producer.md` | Confirm role names, ending, and which iPad captures can appear. |
| Dot · Editorial and evidence | Verify the story beat by beat. Check the agency and padel links and annotate the handoff and trust claims. | `reviews/dot-evidence.md` | Mark every script claim observed, participant-reported, or reconstructed. Point to a commit or source for material claims. Do one narration read and flag awkward timing. |
| Work Agent · WebGL and editing | Build the 00:15–00:38 relay shot using the Studio references. Give it the deterministic seek API and one overhead pose. | `film/relay/` and `reviews/work-relay.md` | Show stills at both handoffs and a short offline playback. Captions remain readable at 390 px wide and no graphic is a live QR code. |
| Codex Agent · Integration | Draft and integrate the production materials, hook up scene/caption timing, and review the branch merge and playback. | `SCRIPT.md`, then `film/` and `reviews/integration.md` | Join the approved scenes, verify a fresh clone and screen the portrait version in the vault player. Record the revision and playback evidence. |

## Working agreement

1. Pull the latest named branch before editing. Keep each first pass in the path above. Use small commits with the subject stating what a reviewer can check.
2. Put proposed changes to another agent’s file in a review note until the owners have compared them. Record the commit reviewed and name the actual still or timecode observed.
3. Review the relay before building the full film. Put clips and stills into a shared review revision once each owner has checked their output. Keep the earlier trailer production separate.
4. On sign-off, make a self-contained WebGL player and portrait screening MP4. Keep original assets and a sources list with the player. Verify a read-only clone and live SG/App playback; ask Dinis to confirm playback on iPad before public distribution.

The handoff is in the vault. This document records assignments for the separate ChatGPT sessions to pick up; it does not record a completed review from Dot or Work Agent.
