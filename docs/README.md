# Documentation Website

This folder contains the Quarto source for the public plugin directory. The published site uses the same basic visual language as the [AI in Education Policies reference site](https://peter.beens.ca/ai-in-education-policies/), including navbar search, teal and rust accents, focused landing-page copy, and a Buy Me a Coffee link.

The intentional site pages are:

- [Home](index.qmd)
- [Presenter Thanks](presenter-thanks/index.qmd)
- [Presenter Thanks privacy policy](presenter-thanks/privacy.qmd)
- [Presenter Thanks support](presenter-thanks/support.qmd)
- [Presenter Thanks terms of service](presenter-thanks/terms.qmd)
- [Obsidian Notes](obsidian-notes/index.qmd)
- [Obsidian Notes privacy policy](obsidian-notes/privacy.qmd)
- [Obsidian Notes support](obsidian-notes/support.qmd)
- [Obsidian Notes terms of service](obsidian-notes/terms.qmd)
- [HumanEyes](humaneyes/index.qmd)
- [HumanEyes privacy policy](humaneyes/privacy.qmd)
- [HumanEyes support](humaneyes/support.qmd)
- [HumanEyes terms of service](humaneyes/terms.qmd)
- The plugin collection is listed directly on the home page.

Each public plugin gets a dedicated folder under `docs/`. Its `index.qmd` is the user-facing landing page, and plugin-specific policy pages such as `privacy.qmd` stay beside it. Quarto publishes these as stable folder URLs, which are used by the plugin manifest.

The pinned site navbar adds a breadcrumb path for plugin pages, such as `Home | Obsidian Notes | Privacy`. The plugin link remains visible even on the plugin landing page. Plugin landing pages keep Privacy, Support, and Terms as separate content sections.

Preview the site with `quarto preview docs`, which uses the fixed local address
`http://localhost:4444/`. Build it with `quarto render docs`. The preview server
reloads saved changes automatically; stop it with `Ctrl+C`. If an old browser
tab shows `Bad resource ID` or a different `localhost` port, close that tab and
reopen `http://localhost:4444/`. Run only one preview server at a time, and
stop preview before a full render if Quarto reports an `unable to open database
file` cache error. The generated `docs/_site/` directory is deployment output
and is ignored by Git.

## Repository Documentation

- [Plugin source notes](plugins/README.md) — internal descriptions and usage guidance.
- [Migration records](migrations/README.md) — source mapping, decisions, and status for migrated Custom GPTs.
- [Reference documents](references/README.md) — archived external requirements and refresh instructions.
