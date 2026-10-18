# HumanEyes Migration

## Status

Initial skill-only package created from the archived source instructions and
locally validated. The package is intended for use in both ChatGPT and Codex.

## Source

- Original source archive: `/Volumes/SSD-2TB/GitHub/My-Custom-GPT-Archive-Private/gpts/HumanEyes`
- Original instructions: `instructions.md`
- Supporting reference: `files/phrases.md`
- Icon: `logo.png`

## Migrated Files

- `instructions.md` became `skills/humaneyes/SKILL.md`, with references to the
  original GPT removed and platform-neutral ChatGPT and Codex availability added.
- `files/phrases.md` became `skills/humaneyes/references/phrases.md`.
- The upstream `stop-slop` MIT license was reviewed; the source credit and
  required copyright and permission notice are retained in `phrases.md`. The
  notice is labeled as covering only the stop-slop material; the rest of
  HumanEyes is licensed separately by Peter Beens, and the Claude skill's
  `license` frontmatter states both.
- `logo.png` became `assets/icon.png`.
- The root manifest and `.codex-plugin` compatibility overlay use version `0.1.0`.

## Verification

- [x] Inspect the source instructions and supporting reference.
- [x] Verify and copy the icon.
- [x] Create root and compatibility manifests.
- [x] Add the package to the repository marketplace.
- [x] Add the public website landing page and policy pages.
- [x] Review the phrase-reference license and preserve its attribution notice.
- [ ] Validate final public URLs after deployment.
- [ ] Build and inspect the submission ZIP.
- [ ] Test representative prompts in ChatGPT and Codex.
