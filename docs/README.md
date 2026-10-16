# Documentation Website

This folder contains the Quarto source for the public plugin directory. The published site uses the same basic visual language as the [AI in Education Policies reference site](https://peter.beens.ca/ai-in-education-policies/), including navbar search, teal and rust accents, focused landing-page copy, and a Buy Me a Coffee link.

The intentional site pages are:

- [Home](index.qmd)
- [Presenter Thanks](presenter-thanks/index.qmd)
- [Presenter Thanks privacy policy](presenter-thanks/privacy.qmd)
- [Obsidian Notes](obsidian-notes/index.qmd)
- [Obsidian Notes privacy policy](obsidian-notes/privacy.qmd)
- [Obsidian Notes support](obsidian-notes/support.qmd)
- [Obsidian Notes terms of service](obsidian-notes/terms.qmd)
- The plugin collection is listed directly on the home page.

Each public plugin gets a dedicated folder under `docs/`. Its `index.qmd` is the user-facing landing page, and plugin-specific policy pages such as `privacy.qmd` stay beside it. Quarto publishes these as stable folder URLs, which are used by the plugin manifest.

Render the site locally with `quarto render docs`. The generated `docs/_site/` directory is deployment output and is ignored by Git.

## Repository Documentation

- [Plugin source notes](plugins/README.md) — internal descriptions and usage guidance.
- [Migration records](migrations/README.md) — source mapping, decisions, and status for migrated Custom GPTs.
- [Reference documents](references/README.md) — archived external requirements and refresh instructions.
