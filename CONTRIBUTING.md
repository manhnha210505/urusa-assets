# Contributing to Urusa Assets

Thank you for contributing to the Urusa ecosystem.

This document defines the standards and workflow for managing shared brand assets.

## 1. Directory Structure

Organize assets into the appropriate directories:

| Directory  | Purpose                           |
| ---------- | --------------------------------- |
| 1-branding | Official logos and brand identity |
| 2-icons    | Application and community icons   |
| 3-embeds   | Images used in Discord embeds     |
| 4-banners  | Promotional and community banners |

Additional directories may be created when necessary.

## 2. Naming Conventions

Use lowercase kebab-case for new files and directories.

Recommended:

- urusa-primary-logo.png
- discord-support-banner.png
- verification-icon.png
- dark-mode-logo.png

Avoid:

- Logo New.png
- Banner_Final_2.png
- image (1).png
- unnamed.png

Preserve existing published paths unless a rename
has been reviewed and approved.

## 3. Supported Formats

- PNG
- JPG / JPEG
- WebP
- GIF
- SVG
- ICO
- AVIF

Use an appropriate format and optimize file sizes
without unnecessarily reducing visual quality.

## 4. Contribution Workflow

### Step 1: Synchronize

```bash
git switch main
git pull --ff-only origin main
```

### Step 2: Create a Branch

```bash
git switch -c assets/your-asset-name
```

### Step 3: Make Changes

Add, update, or remove the required assets.

Before removing or renaming an existing asset,
verify whether its URL is used by:

- Discord Bots
- Ticket Panels
- Webhooks
- Websites
- Other applications

### Step 4: Generate Documentation

```bash
python3 scripts/generate_readme.py
```

### Step 5: Review Changes

```bash
git status
git diff --stat
```

### Step 6: Commit Changes

```bash
git add -A
git commit -m "feat: add new brand assets"
```

### Step 7: Push

```bash
git push -u origin assets/your-asset-name
```

### Step 8: Open a Pull Request

Create a Pull Request targeting the main branch.

Include a description of the changes, affected
assets, and any potential URL compatibility issues.

## 5. Commit Message Convention

Use Conventional Commits.

| Type     | Purpose                 |
| -------- | ----------------------- |
| feat     | Add new assets          |
| fix      | Correct existing assets |
| refactor | Reorganize directories  |
| chore    | Repository maintenance  |
| docs     | Update documentation    |
| ci       | Update automation       |
| revert   | Revert previous changes |

Examples:

```text
feat: add discord support banner
fix: correct logo transparency
refactor: reorganize branding assets
chore: remove unused assets
docs: update contribution guidelines
ci: improve asset validation
```

## 6. Asset Management Policy

- Avoid duplicate assets.
- Preserve official branding standards.
- Upload only assets you are authorized to share.
- Do not overwrite assets without reviewing their usage.
- Obtain approval before deleting published assets.
- Update affected integrations when URLs change.
- Keep original source files backed up appropriately.

## 7. Documentation Policy

README.md is automatically generated.

To update documentation, edit:

- README.template.md
- CONTRIBUTING.md

Do not manually modify the generated Asset Library.

Run the README generator before submitting a Pull Request.

## 8. Security Policy

This repository is public.

Never commit:

- Passwords
- API keys
- Authentication tokens
- Customer data
- Private documents
- Ticket transcripts
- Confidential source code

Do not use force-push on the main branch.

## 9. Review Policy

All asset changes should be reviewed before merging.

Reviewers should verify:

- Asset quality
- Naming conventions
- Directory placement
- Image URL compatibility
- Documentation updates
- Security and privacy compliance

---

Maintained by the Urusa Hideout team.
