# Working on the video vault

This vault is the shared production workspace for *Tonight, we laugh.* Read the [production instructions](productions/uk-comedy-trailer/AGENTS.md) when changing the film, its sources or its export.

## Give every commit a version

Use one increasing vault release sequence. Historical Studio and Vault Notebook records retain their original numbers. The next release after the numbering correction at `v0.2.3` is `v0.2.4`. Advance the patch once for each new release commit, including fixes and review notes. Write the release record by hand alongside the work.

1. Pull the current shared vault before starting. Read [VERSION](VERSION) and [the studio release index](versions/index.json). Coordinate with active collaborators so each number belongs to one commit.
2. Write the new number to `VERSION`. Add `versions/<version>.json` using the first release as a template. Record the date, what changed, the affected files, the exact commit subject and the current parent commit ID. Begin the subject with the new version followed by a space. SGit History shows the resulting commit ID beside this subject.
3. Set `current` in the studio release index and prepend the new entry. Keep previous release records intact. The [Vault Notebook archive](versions/notebook-index.json) preserves the earlier notebook’s own numbering.
4. Run `python admin/build.py` from the vault root to refresh the standalone views and their embedded release details. Open Screening, the interactive programme and Experiments locally to check the release links and the edited features.
5. Commit the work, the version pointer and its release files together using that exact subject. After pushing, confirm the shared History entry, release details and edited features in a fresh read-only view.

If the shared head moves, carry pending work to the new head before committing. When a pull would create an automatic merge commit, apply the pending changes in a fresh clone and use the next available version.

[SGit vault version guidance](https://sgit.ai/docs/guidance/index.html) · [SGit website release history](https://sgit.ai/admin/versions.html)
