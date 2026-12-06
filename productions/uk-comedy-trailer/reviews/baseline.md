# Starting cut review

Reviewed 6 December 2026. This note covers the reconstructed cut and the chart evidence delivered with it. [Prototype](../film/index.html) · [Screenshot](../data/original-screenshot.png) · [Transcription](../data/movies.json)

## Chart check

The screenshot is filtered to United Kingdom, all services, films and comedy, sorted by ascending rank. The chart reports 22 matching entries. Eight are visible. Their titles, services, ranks, ratings and runtimes match the transcription. Each rank belongs to the service in its row. The “world” field in the data is a creative direction for the film.

| Film | Service | Service rank | Rating | Minutes |
| --- | --- | ---: | ---: | ---: |
| Scene | Netflix | 1 | 8.1 | 149 |
| Home Alone | Disney+ | 1 | 7.5 | 103 |
| The Man with the Bag | Prime Video | 1 | 6.2 | 114 |
| Steps | Netflix | 2 | 7.2 | 107 |
| The Gallerist | Netflix | 3 | 6.3 | 94 |
| In a Holidaze | Netflix | 8 | 6.9 | 107 |
| Guarding Stars | Netflix | 9 | 6.7 | 109 |
| Toy Story 5 | Disney+ | 10 | 8.2 | 102 |

These figures describe the supplied screenshot. The cut embeds the same eight records in its HTML, so an edit to the JSON also needs to reach the player.

## Browser check

Opened the supplied HTML in Chromium using a 390 × 844 mobile viewport with external image requests blocked. Seeking to 0, 5, 12 and 61 seconds displayed “Tonight, we laugh.”, “Scene”, “Home Alone” and “Less scrolling. More laughing.” respectively. Playback advanced from 63.9 seconds to the end and Replay restarted the cut. WebGL initialized. Enabling sound started the Web Audio context. Listening on a physical device remains a production check.

The image counter stayed at 0 of 4. Four film panels have remote image candidates and the other four have no assigned photograph. The first transition review needs local, cleared imagery and frames showing how the window carries from one scene into the next. [Asset candidates](../assets/manifest.json)
