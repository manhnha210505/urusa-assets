# Urusa Assets

Official brand assets and media resources for **Urusa Hideout** and **Urusa Hub**.

![Assets](https://img.shields.io/badge/Assets-{{TOTAL_ASSETS}}-9B59B6)
![Hosting](https://img.shields.io/badge/Hosting-GitHub%20Pages-238636)
![README](https://img.shields.io/badge/README-Automated-0969DA)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-9B59B6)

---

## 📖 About

Urusa Assets is the centralized asset repository for the Urusa ecosystem.

This repository provides publicly accessible resources for:

- Urusa Hideout
- Urusa Hub
- Discord Bots
- Discord Embeds
- Webhooks
- Websites
- Community Branding

## 📊 Repository Overview

| Property       | Value                   |
| -------------- | ----------------------- |
| Total Assets   | {{TOTAL_ASSETS}}        |
| Hosting        | GitHub Pages            |
| Documentation  | Automatically generated |
| Default Branch | main                    |

---

## 🚀 Quick Start

### Using an asset

1. Navigate to the Asset Library below.
2. Expand the appropriate folder.
3. Select an asset.
4. Copy its GitHub Pages URL or Raw URL.
5. Use the URL in your application or Discord embed.

### Contributing assets

Clone the repository:

```bash
git clone https://github.com/manhnha210505/urusa-assets.git
cd urusa-assets
```

Synchronize the repository and create a branch:

```bash
git switch main
git pull --ff-only origin main
git switch -c assets/your-asset-name
```

Add, update, or remove assets in the appropriate directory.

Generate the updated README:

```bash
python3 scripts/generate_readme.py
```

Commit and push your changes:

```bash
git add -A
git commit -m "feat: add new brand assets"
git push -u origin assets/your-asset-name
```

Create a Pull Request targeting the `main` branch.

---

## 🤝 Contributing

Contributions from authorized Urusa team members are welcome.

Please follow these basic guidelines:

- Use lowercase kebab-case file names.
- Organize assets into appropriate directories.
- Avoid duplicate or unnecessary files.
- Never upload confidential information.
- Do not rename or delete published assets without approval.
- Use descriptive Conventional Commit messages.
- Submit changes through Pull Requests.

Read the [Contribution Guidelines](CONTRIBUTING.md) before making changes.

---

## 📂 Asset Library

{{ASSET_LIBRARY}}

---

## ⚙️ Automation

This repository uses Python and GitHub Actions to maintain its asset catalog.

The automated system provides:

- Dynamic folder detection
- Recursive directory scanning
- Hierarchical asset navigation
- Image previews
- Copyable image URLs
- Automatic URL encoding
- Asset statistics
- Automatic documentation generation
- GitHub Pages deployment

> [!IMPORTANT]
> README.md is automatically generated.
> Edit README.template.md to update the documentation.
> Do not manually edit the generated Asset Library.

---

## 🔒 Security

This is a public repository.

Never upload:

- Passwords or authentication tokens
- API keys or private credentials
- Customer information
- Private source code
- Internal documents
- Ticket transcripts

---

## 🔗 Links

- [GitHub Repository](https://github.com/manhnha210505/urusa-assets)
- [Contribution Guidelines](CONTRIBUTING.md)
- [GitHub Actions](https://github.com/manhnha210505/urusa-assets/actions)

---

Maintained by **Urusa Hideout**.

© Urusa. All rights reserved.
