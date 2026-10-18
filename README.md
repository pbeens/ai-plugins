# ChatGPT Plugins

This repository is the GitHub-managed source of truth for a collection of ChatGPT plugins migrated from public Custom GPTs.

It is intended to hold plugin packages, reusable skills, icons, marketplace metadata, migration notes, validation tools, and distributable ZIP files.

The `docs/` folder is also a Quarto website that can be published through GitHub Pages. It includes built-in site search, a focused plugin catalog, direct plugin links, and a Buy Me a Coffee link.

Preview or build the website locally with Quarto:

```bash
# Start a live local preview at http://localhost:4444/.
quarto preview docs

# Build the complete static website.
quarto render docs
```

The preview server watches the source files and refreshes as you edit. This
project uses port `4444` so the preview address remains stable. Stop it with
`Ctrl+C`. The build writes the generated site to `docs/_site/`; that directory
is deployment output and is ignored by Git.

If an old browser tab shows `Bad resource ID` or points to a different
`localhost` port, close that tab and open `http://localhost:4444/` after
starting the preview again. Run only one preview server at a time. Stop the
preview server before running a full `quarto render docs` if Quarto reports an
`unable to open database file` cache error.

## Create Your Own GitHub-Managed Plugin Marketplace

This workflow is useful when you have one or more existing Custom GPTs and want to maintain their plugin or skill definitions through GitHub.

### 1. Create a public or private GitHub repository

The GitHub account used to import the marketplace must be able to read the marketplace repository and every repository referenced by it. Public and private GitHub repositories are supported.

Review all repository contents before importing. A marketplace sync can add valid plugins from later repository changes.

### 2. Use the required marketplace layout

At minimum, the selected marketplace directory must contain:

```text
.agents/
└── plugins/
    └── marketplace.json
```

Each local plugin should be stored separately, for example:

```text
plugins/
└── presenter-thanks/
    ├── plugin.json
    └── skills/
        └── presenter-thanks/
            └── SKILL.md
```

The portable package manifest is the root `plugin.json`. A `.codex-plugin/plugin.json` file may be included as a compatibility overlay for clients that require it; keep its identity and version synchronized with the root manifest.

The marketplace manifest points to the plugin with a repository-relative path:

```json
{
  "name": "my-plugins",
  "interface": {
    "displayName": "My Plugins"
  },
  "plugins": [
    {
      "name": "presenter-thanks",
      "source": {
        "source": "local",
        "path": "./plugins/presenter-thanks"
      }
    }
  ]
}
```

The marketplace path is relative to the selected marketplace root, not to `.agents/plugins/`.

### 3. Preserve an existing plugin identity when needed

To move an existing workspace plugin to GitHub management, use the plugin's admin-side ID in the matching marketplace entry:

```json
{
  "name": "presenter-thanks",
  "pluginId": "plugin_example_id",
  "source": {
    "source": "local",
    "path": "./plugins/presenter-thanks"
  }
}
```

Do not put `pluginId` in the plugin's own `plugin.json`. The existing plugin must be in the same workspace and have the same plugin name for the takeover to work.

### 4. Import the marketplace in ChatGPT

In ChatGPT, open:

1. Workspace settings.
2. Plugins.
3. Add.
4. Import marketplace.

Enter the GitHub repository URL only, without a branch or folder URL. If the marketplace manifest is below the repository root, enter that directory in Path. Do not enter `marketplace.json` itself.

You may optionally specify a branch, tag, or commit. A branch receives future commits; a fixed commit keeps the marketplace at that revision.

Review the import results and configure each plugin's workspace installation and authentication policies.

### 5. Maintain and sync the marketplace

New marketplaces normally check for updates daily. You can request an immediate update from Workspace settings > Plugins > Marketplaces > Sync now.

Review repository changes before merging them. A sync can add new marketplace entries and update existing plugins. If an update is invalid, the previous working version is retained until the repository is fixed and synced again.

Removing an entry from GitHub does not delete the imported workspace copy; it is marked as no longer in source. Deleting the marketplace in ChatGPT removes its imported plugins.

### 6. Validate before importing

Before importing or syncing, verify that:

- `.agents/plugins/marketplace.json` is valid JSON.
- Every marketplace source path exists.
- Every plugin has its required manifest.
- The portable plugin manifest is the root `plugin.json`.
- Every packaged skill has a valid `SKILL.md`.
- Existing `pluginId` values are recorded only in the marketplace entry.
- No private instructions, credentials, tokens, or unrelated files are included.

This repository includes validation and packaging automation so these checks can run locally and through GitHub Actions.

Generated submission packages are written to `exports/OpenAI/` and
`exports/Claude/`. OpenAI packages use the Agent Plugin layout; Claude packages
are standalone skills. The archives are intentionally tracked in Git so updated
ZIP files remain visible in the repository and can be downloaded from GitHub.

### Claude skill uploads

`exports/Claude/<skill-name>-<version>.zip` files are ready to upload under
**Customize > Skills** on claude.ai. Each holds one skill folder with `SKILL.md`
at its root. The repository does not build Claude plugin packages
(`.claude-plugin/plugin.json`); add that only if a Claude marketplace or directory
submission is planned.

Claude wording lives in `plugins/<plugin-name>/claude/`, an overlay that mirrors
only the skill files that differ from the shared source. The packager merges it
over `skills/` and fails when:

- a skill mentions ChatGPT, OpenAI, Codex, or GPTs, or calls itself a plugin;
- a `name` or `description` breaks Claude's upload limits (description at most
  200 characters);
- the shared source changed after its overlay was adapted.

To adapt a plugin, follow [skills/adapt-for-claude/SKILL.md](skills/adapt-for-claude/SKILL.md),
then run:

```bash
python3 scripts/package_plugins.py --record-overlays
```

Use `--record-overlays` only after creating or updating an overlay. Plain
`python3 scripts/package_plugins.py` rebuilds every ZIP.

## OpenAI Reference

Follow the current OpenAI guidance for importing and syncing plugin marketplaces from GitHub:

[Importing and syncing plugin marketplaces from GitHub](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github)

OpenAI's documentation is authoritative for supported manifest formats, import fields, plugin identity preservation, workspace access, synchronization, and removal behavior.

For public-directory eligibility and review expectations, also follow the official [OpenAI Plugin Guidelines](https://developers.openai.com/plugins/plugin-guidelines). These guidelines apply to skills-only plugins as well as plugins with MCP servers or optional UI. In particular, review each plugin's purpose and originality, reliability, clear naming and descriptions, privacy practices, respect for user intent, and any applicable safety requirements before submission.

An archived copy of the guidelines and a refresh command are maintained in [docs/references](docs/references/README.md).

## Repository Structure

- `.agents/plugins/` — marketplace configuration.
- `plugins/` — self-contained plugin packages.
- `docs/` — user-facing plugin pages and migration documentation.
- `scripts/` — validation and packaging utilities.
- `skills/` — repository-local agent skills, such as `adapt-for-claude`.
- `.github/workflows/` — automated checks.
- `tasks.md` — active work and handoff notes.
- `prompts.md` — concise log of program-related prompts.

The documentation site source lives in `docs/*.qmd`; generated files are written to `docs/_site/` and are deployed by `.github/workflows/pages.yml`.

## Public Submission Preflight

Before uploading a plugin ZIP to the OpenAI Plugins dashboard, confirm all of the following:

- The plugin's primary icon is included in the ZIP, is square, is at least 256 × 256 pixels, and is no more than 5 MiB.
- For Agent Plugins packages, `logo` and `composerIcon` are nested under `extensions.com.openai.interface` and point to real files inside the ZIP.
- The category exactly matches a supported dashboard category and agrees with the category selected during submission; the long description should identify the plugin's main purpose, intended users, and limitations in its opening text.
- The website and privacy-policy URLs are deployed and accessible without a login before uploading.
- Each public plugin has a dedicated website folder with `index.qmd` for its landing page and a sibling `privacy.qmd` (or other policy page) for plugin-specific policies; the manifest URLs point to the deployed pages in that folder.
- Support, terms, and any other URLs requested by the submission portal are also published and tested.
- The ZIP is rebuilt after every manifest or asset change and inspected before upload.

Skills-only plugins do not require MCP servers, reviewer credentials, test cases, or demo recordings. They still require complete listing metadata and a valid app icon.
