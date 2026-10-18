# Claude Skill and Plugin Sharing Guidance

> **Source:** User-provided guidance from Claude, saved October 18, 2026. Treat
> platform requirements as review notes and verify them against current Claude
> documentation before public submission.

There are four ways to share a skill, depending on how public you want it to
be.

## 1. Share the files

Post the skill folder on GitHub or a website, or distribute the ZIP. Anyone can
upload it under **Customize > Skills**. Because the skill format is open, the
same folder can also work in Codex, Copilot, Gemini CLI, and other compatible
tools. HumanEyes already has public pages on `peter.beens.ca`, so a download
link there is a possible distribution path.

## 2. Use a private or personal marketplace

Wrap the skill as a plugin and list it in a `marketplace.json` file in a GitHub
repository. Users who have the URL can add it from **Customize > Plugins** or
from the Claude Code command line and receive updates when the repository
changes. This model is suitable for a collection of educator skills.

## 3. Submit to Anthropic's public directory

The Claude directory is managed through the [developer portal](https://claude.ai/directory/manage).
The supplied guidance says that users on Pro, Max, Team, and Enterprise plans
can find and add approved plugins on claude.ai and in Cowork, and use them in
Claude Code. It also identifies these pre-submission requirements:

- A plugin wrapper with `.claude-plugin/plugin.json`.
- A README of at least 40 words explaining what the plugin does, how to use it,
  and what data it sends.
- A license, supplied either as a `LICENSE` file or as a `license` field in the
  manifest.

## 4. Share within an organization

On Team and Enterprise plans, a skill can be shared and published to an
organization through the **Customize > Skills** controls. This is intended for
colleagues rather than public distribution and may suit a school board or
similar organization using Claude.

## HumanEyes licensing checkpoint

The HumanEyes phrase list was copied from Hardik Pandya's `stop-slop`
repository. Before publishing HumanEyes as a Claude plugin, check that
repository's license and retain the required credit line. The HumanEyes plugin
license must be compatible with redistribution. If redistribution is not
allowed, rewrite the phrase list in original wording before packaging it.

The repository's [MIT license](https://raw.githubusercontent.com/hardikpandya/stop-slop/main/LICENSE)
was checked on October 18, 2026. It permits copying and redistribution as long
as the copyright and permission notice are retained. HumanEyes now preserves
the source credit and reproduces that notice in `phrases.md`.

## Repository implications

The repository builds only standalone skill uploads for **Customize > Skills**,
written to `exports/Claude/`, each with one skill folder and `SKILL.md` at its
root. The claude.ai upload form limits `description` to 200 characters, and the
packager enforces that limit. See `skills/adapt-for-claude/SKILL.md`.

Claude plugin packages are not built. If a marketplace or directory submission
is planned later, a plugin package would use the Claude Code layout:

```text
humaneyes/
├── .claude-plugin/
│   └── plugin.json
└── skills/
    └── humaneyes/
        ├── SKILL.md
        └── references/
            └── phrases.md
```

This reference does not by itself authorize public submission, marketplace
publication, or a license choice. Those decisions require a separate review.
