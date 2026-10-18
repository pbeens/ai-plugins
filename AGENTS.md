# AGENTS.md

## Purpose

This repository is the GitHub-managed source of truth for a public collection of ChatGPT plugins migrated from Custom GPTs.

It stores plugin definitions, reusable skills, metadata, icons, migration notes, validation tools, packages, and marketplace configuration.

## Scope

- Migrate public Custom GPTs into plugin and skill format.
- Maintain multiple plugins in one repository.
- Preserve existing plugin IDs where applicable.
- Validate plugin structure and metadata.
- Create OpenAI and Claude ZIP packages for submission or archival.
- Maintain the GitHub marketplace configuration.
- Document GPT-to-plugin mappings and migration status.

## Folder Map

- `.agents/plugins/` — marketplace configuration.
- `plugins/` — self-contained plugin packages.
- `docs/` — user-facing plugin pages and migration documentation.
- `scripts/` — shared validation and packaging utilities.
- `skills/` — repository-local agent skills, such as `adapt-for-claude`.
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

## Public Submission Preflight

Before creating a ZIP for public submission, verify the exact package that will be uploaded:

- The primary icon is a square PNG, at least 256 × 256 pixels, no more than 5 MiB, and included in the ZIP.
- `logo` and `composerIcon` are inside `extensions.com.openai.interface` for the portable root manifest.
- The category is an exact supported dashboard category, agrees with the dashboard selection, and the long description plainly states the plugin's purpose, intended users, and limitations in its opening text.
- `websiteURL` identifies the plugin and is publicly reachable without a login.
- `privacyPolicyURL` points to a published, publicly reachable privacy policy that matches the plugin's actual data practices.
- Verify the final URLs against the deployed custom domain, not only the GitHub Pages fallback URL.
- Any support, terms, or other policy URLs required by the submission portal are published and verified before upload.
- The ZIP is rebuilt after metadata changes and inspected for hidden files, missing assets, and stale manifests.
- Skills-only plugins do not need MCP test cases, reviewer credentials, or a demo recording, but they still need complete listing metadata and a valid icon.
- Before public submission, review the official [OpenAI Plugin Guidelines](https://developers.openai.com/plugins/plugin-guidelines), including purpose and originality, reliability, clear descriptions, privacy, respect for user intent, and safety requirements.
- Give every public plugin a dedicated website folder under `docs/<plugin-name>/`.
- Put the plugin landing page at `docs/<plugin-name>/index.qmd` and keep plugin-specific policy pages, including `privacy.qmd`, in that same folder.
- Set `websiteURL` to the deployed plugin folder URL and `privacyPolicyURL` to the deployed policy page within that folder.

## Plugin Organization

- Use lowercase kebab-case for plugin and skill directories.
- Keep each plugin self-contained under `plugins/<plugin-name>/`.
- Use a root `plugin.json` as the portable package manifest.
- Retain `.codex-plugin/plugin.json` only as a synchronized compatibility overlay when needed.
- Put reusable workflow instructions in `skills/<skill-name>/SKILL.md`.
- Put icons and visual assets in the plugin's `assets/` folder.
- Put Claude-specific skill wording in `plugins/<plugin-name>/claude/`, mirroring
  only the `skills/` files that differ. Use the `skills/adapt-for-claude` skill to
  create or refresh these overlays; never edit the shared `skills/` source just to
  suit Claude.
- Keep migration explanations in `docs/migrations/`.

## Scripts and Automation

- Put shared utilities in `scripts/`, not the repository root.
- Scripts should be safe to run repeatedly.
- Validation should fail clearly and explain how to fix the problem.
- Packaging should produce deterministic, clearly named ZIP files under
  `exports/OpenAI/` and `exports/Claude/`.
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
