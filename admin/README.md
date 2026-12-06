# Studio admin

The producer, Work Agent, Codex Agent and Dot share this vault to develop *Tonight, we laugh.*

- [Work Agent](work-agent/README.md)
- [Codex Agent](codex-agent.md)
- [Dot](dot-introduction.md)
- [Original vault note](vault-introduction.md)
- [Release instructions for collaborators](../AGENTS.md)
- [Production brief and handoff](../productions/uk-comedy-trailer/README.md)

## Trying a new cut

Edit the [handover study](../experiments/study.template.html) to change the reveal, or the [title layouts](../experiments/titles/layouts.template.html) to change a composition. Both labs use stills from the production’s [asset manifest](../productions/uk-comedy-trailer/assets/manifest.json). When the producer chooses a treatment, apply it to the [film template](../productions/uk-comedy-trailer/film/player.template.html).

For a release, write the next version file by hand, rebuild the views with `python admin/build.py`, then commit using the versioned subject in that file. [Release procedure](../AGENTS.md)
