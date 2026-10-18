---
name: adapt-for-claude
description: Adapt a plugin in this repository into an upload-ready Claude skill ZIP. Use when asked to convert, port, or package a plugin for Claude, or when packaging reports a stale or invalid Claude overlay.
---

# Adapt for Claude

Turn a plugin under `plugins/<plugin-name>/` into files ready to upload to Claude.
The plugin's shared `skills/` tree stays the source of truth for ChatGPT and
Codex. Claude-specific wording goes in a Claude overlay, which holds only the
files that need to differ.

## Layout

```text
plugins/<plugin-name>/
├── skills/<skill-name>/SKILL.md          shared source (do not edit for Claude)
└── claude/
    ├── adapted-from.json                 source hashes, written by the packager
    └── skills/<skill-name>/SKILL.md      Claude-adapted copy (only if it differs)
```

Running `python3 scripts/package_plugins.py` merges the overlay over the shared
skills and writes:

- `exports/Claude/<skill-name>-<version>.zip`, the file to upload under
  **Customize > Skills** on claude.ai. It holds a single `<skill-name>/` folder
  with `SKILL.md` at that folder's root.
- `exports/OpenAI/<plugin-name>-<version>.zip`, unchanged, with `claude/` left out.

## Workflow

1. Read the plugin's `plugin.json`, then read every file under its `skills/`
   folder, including the `references/` files.
2. List each problem from the checklist below, with its file and line.
3. For each skill file that needs a change, copy it to the same relative path
   under `plugins/<plugin-name>/claude/` and edit only the copy. Files that
   need no change get no overlay.
4. Run `python3 scripts/package_plugins.py --record-overlays` to record which
   source version each overlay was adapted from and to build every ZIP.
5. Fix any packaging error and run the packager again, without
   `--record-overlays` unless you changed the overlay.
6. List the contents of the skill ZIP with `unzip -l` and read the adapted
   `SKILL.md` from inside it to confirm the result.
7. Report the ZIP paths and each change you made.

When the packager says a shared source changed after its overlay was adapted,
compare the new source with the overlay. Carry the source changes into the
overlay, keep the Claude adaptations, then run step 4 again.

## Adaptation checklist

### Upload format (enforced by the packager)

- `name` is lowercase kebab-case, at most 64 characters, matches the skill
  folder, and does not contain `claude` or `anthropic`.
- `description` is at most 200 characters, the claude.ai upload limit. It says
  what the skill does and when to use it, and it has no XML tags.
- `SKILL.md` sits directly inside the skill folder, with bundled files beside it
  (for example `references/`).

### Platform language (enforced by the packager)

- Remove references to ChatGPT, OpenAI, Codex, GPTs, and Custom GPTs. Delete
  availability claims such as "This skill is available in ChatGPT and Codex"
  rather than replacing them with Claude claims.
- Inside skill files, call the skill a skill, not a plugin. For example,
  "this plugin's configuration" becomes "this skill's configuration".
- Rewrite rules about ChatGPT-only output artifacts, such as
  `:chatgpt-content-reference{...}` citation tags, as general rules against
  tool- or platform-generated markup, or remove them when they do nothing in
  Claude.

### Behavior (review by hand)

- Keep the skill's behavior, tone, output format, and safety rules the same.
  This is a port, not a rewrite.
- Replace ChatGPT-specific UI or tool names (GPT Builder, Canvas, "Actions",
  "Knowledge files", DALL-E, browsing) with neutral wording or Claude
  equivalents only when the instruction still makes sense. Otherwise remove it.
- Keep licensing and attribution notices in reference files unchanged.
- Keep the shared source unchanged unless the user asks for that. If a fix
  would help every platform, suggest making it in the shared source instead of
  the overlay.

## Limits

- Claude's limits and upload rules can change. Before a public submission,
  check them against current Claude documentation and
  `docs/references/claude-plugin-sharing.md`, and update the packager's
  constants if they have changed.
- Do not upload, publish, or submit anything yourself. Hand the ZIP paths to
  the user.
