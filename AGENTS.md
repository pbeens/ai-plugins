# AGENTS.md

## Purpose

This repository is the GitHub-managed source of truth for a public collection of ChatGPT plugins migrated from Custom GPTs.

It stores plugin definitions, reusable skills, metadata, icons, migration notes, validation tools, packages, and marketplace configuration.

## Scope

- Migrate public Custom GPTs into plugin and skill format.
- Maintain multiple plugins in one repository.
- Preserve existing plugin IDs where applicable.
- Validate plugin structure and metadata.
- Create ZIP packages for submission or archival.
- Maintain the GitHub marketplace configuration.
- Document GPT-to-plugin mappings and migration status.

## Folder Map

- `.agents/plugins/` — marketplace configuration.
- `plugins/` — self-contained plugin packages.
- `docs/` — user-facing plugin pages and migration documentation.
- `scripts/` — shared validation and packaging utilities.
- `.github/workflows/` — GitHub automation.
- `tasks.md` — active plans, open questions, and handoff notes.
- `prompts.md` — program-related user prompt history.

## Rules for Agents

- Read this file before modifying the repository.
- Read `tasks.md` when active work is being tracked.
- Inspect existing files before changing them.
- Preserve existing user work and avoid unrelated cleanup.
- Make the smallest change that satisfies the request.
- Ask before making major structural changes.
- Do not commit, push, publish, or change external ChatGPT settings unless explicitly requested.
- Keep generated files understandable and maintainable by hand.
- Do not store secrets, tokens, or private conversation content in this repository.

## Marketplace Rules

- Keep `.agents/plugins/marketplace.json` valid JSON.
- Use repository-relative local plugin paths.
- Preserve an existing plugin ID through the marketplace entry's `pluginId` field.
- Do not place `pluginId` inside a plugin manifest.
- Add new plugins to the marketplace only after their package validates.
- Review marketplace changes carefully because synchronization can import new plugins.

## Plugin Organization

- Use lowercase kebab-case for plugin and skill directories.
- Keep each plugin self-contained under `plugins/<plugin-name>/`.
- Use a root `plugin.json` as the portable package manifest.
- Retain `.codex-plugin/plugin.json` only as a synchronized compatibility overlay when needed.
- Put reusable workflow instructions in `skills/<skill-name>/SKILL.md`.
- Put icons and visual assets in the plugin's `assets/` folder.
- Keep migration explanations in `docs/migrations/`.

## Scripts and Automation

- Put shared utilities in `scripts/`, not the repository root.
- Scripts should be safe to run repeatedly.
- Validation should fail clearly and explain how to fix the problem.
- Packaging should produce deterministic, clearly named ZIP files.
- GitHub Actions may validate and package artifacts, but must not publish or alter workspace settings without explicit authorization.

## Tasks and Prompt Traceability

- Keep this file concise and durable.
- Do not turn this file into a session log, changelog, or task dump.
- Store active plans and changing tasks in `tasks.md`.
- Record program-related user prompts in the root-level `prompts.md` file.
- Keep prompt entries concise, paraphrased, timestamped, and in reverse chronological order.
- Do not log unrelated administrative or meta prompts.

## Skills and Reusable Workflows

When the same migration, validation, packaging, or documentation workflow recurs, identify whether it should become a reusable skill or shared script.

Only add a new skill when the workflow has a clear purpose, repeatable trigger, stable inputs and outputs, and meaningful reuse potential.

## Documentation Updates

When repository behavior, workflow, or policy changes:

- update the relevant `README.md`
- update affected documentation
- update folder indexes when documents are added
- keep internal links relative
- record meaningful migration decisions in the relevant migration document

## Structural Changes

Ask before adding new top-level folders, changing the marketplace layout, replacing existing manifests, or introducing publishing automation.

## Attribution

> [!NOTE]
> This project was initialized using the agentic master prompt provided by [AgenticProjectInitializer](https://github.com/pbeens/AgenticProjectInitializer/blob/main/master-prompt.md).

