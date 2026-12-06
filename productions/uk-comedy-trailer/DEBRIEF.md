# Full production debrief

## Producer intent
Dinis (called Dennis in the initial conversation) wants an Agile Cell capable of making powerful short cinematic films, following the existing Studio productions for Richard Brooks, padel and creative/design agencies. The experiment is a UK comedy streaming discovery trailer in portrait mode. The user wants actual movie imagery, characters/stills where appropriate, a continuous navigable 3D world, animated titles, original sound, and especially meaningful handovers between scenes. Browser playback before expensive rendering is preferred. The user confirmed that the first inline animation and synthesized sound played successfully on their device. Later photographic experiments did not display images.

## Source references (reported in prior conversation; reverify)
- https://data.promptugal.news/streaming/ — user supplied screenshot included. Earlier assistant reported a notice restricting TMDB reuse; verify rights and use authorised data.
- https://newsroom.sgit.ai/articles/we-use-ai-to-write-the-film.html
- https://newsroom.sgit.ai/articles/looking-for-a-job.html
- https://newsroom.sgit.ai/articles/partners-sell-the-agents-build.html
- https://github.com/SovereignWebsite/Site__Agent__Studio (README fetched successfully on dev; actual scene implementations not inspected)
- https://github.com/SovereignWebsite/Site__Sport__Padel
- https://github.com/SovereignWebsite/Site__Sport__Padel__Richard
- https://studio.agents.sovereignweb.site/productions/how-this-was-made/
- https://studio.agents.sovereignweb.site/productions/partner-pitch/
- https://skillsafe.ai/apps/last-boring-slide/ — reference: The Last Boring Slide, three.js, physical metaphors and deterministic animation.

## Iteration history
001 Tonight, We Laugh: 36 seconds, opening 4s, eight 3.5s reveals, closing 4s. Full-screen WebGL shader with luminous tunnels, particles, HTML titles, timeline scrubber, synthesized bass impacts. User confirmed playback and audio.
002 Comedy District: perspective-projected geometry, gateways and screens along a corridor, guided tour and swipe navigation. Canvas-generated typographic textures, one unverified remote poster candidate. Harmonic chimes. User wanted more complete environments and crossovers.
003 Full film: 64 seconds, 4s opening, eight 7s scenes (last 1.7s transition), 4s finale. Procedural shader environments, rhythmic synthesized score, chapter buttons. Not true fully modelled 3D, photos remained outside film. User reported no imagery.
004 Photographic test: 24 seconds, four 6s scenes, CSS perspective panels, crossfade, slide and zoom, image load counter, chimes. Remote image URLs failed on user device. No MP4 was rendered. No independent agents were launched; role passes and audience feedback were simulations.

## SGit collaboration
User wants the assistant to create and push a vault and provide a read-only key. References: https://sgit.ai/ ; https://cli.sgit.ai/ ; https://cli.sgit.ai/llms.txt ; https://pypi.org/project/sgit-ai/ ; https://sgit.ai/demos/vaults/index.html . Prior assistant reported pip package discovery failure and DNS failure for files.pythonhosted.org; no successful installation, vault creation or push. Prior reported stable version 0.27.0 is historical and must be checked. Use network-enabled Codex environment. Vault should contain production data, assets, source, role briefs, reviews and exports; use scoped clones/branches if supported by actual CLI. Never expose production write keys. No credentials were provided in chat.

## Decisions and gaps
Eight rather than ten films because only eight were transcribed from screenshot. Data may contain transcription errors; verify. UK only. Original score synthesized, no commercial music. External imagery candidates unverified and rights uncleared. No actual source reuse from Studio beyond README inspection. No exact export of inline code available in this bundle: consolidated prototype is newly reconstructed from the concepts and data. No final render or device test of this reconstructed prototype.
