
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent

USERNAME = "manhnha210505"
REPOSITORY = "urusa-assets"
BRANCH = "main"

PAGES_URL = f"https://{USERNAME}.github.io/{REPOSITORY}"
RAW_URL = (
    f"https://raw.githubusercontent.com/"
    f"{USERNAME}/{REPOSITORY}/{BRANCH}"
)

CATEGORIES = {
    "branding": "Branding",
    "banners": "Banners",
    "embeds": "Embeds",
    "icons": "Icons",
}

EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp",
    ".gif", ".svg", ".ico", ".avif"
}

sections = []
total_assets = 0

for directory, title in CATEGORIES.items():
    folder = ROOT / directory

    if not folder.exists():
        continue

    images = sorted(
        file for file in folder.rglob("*")
        if file.is_file()
        and file.suffix.lower() in EXTENSIONS
        and not file.name.startswith(".")
    )

    total_assets += len(images)

    sections.append(f"## {title}\n")

    if not images:
        sections.append("*No assets available yet.*\n")
        continue

    sections.append(
        "| Preview | File name | Pages URL | Raw URL |"
    )
    sections.append(
        "| :---: | --- | --- | --- |"
    )

    for image in images:
        path = image.relative_to(ROOT).as_posix()
        encoded = quote(path, safe="/")
        pages = f"{PAGES_URL}/{encoded}"
        raw = f"{RAW_URL}/{encoded}"
        name = image.name.replace("|", "&#124;")

        sections.append(
            f'| <img src="{encoded}" width="100"> '
            f'| {name} '
            f'| [Open]({pages}) '
            f'| [Raw]({raw}) |'
        )

    sections.append("")

content = [
    "# Urusa Assets",
    "",
    "Official brand assets and media resources "
    "for Urusa Hideout and Urusa Hub.",
    "",
    f"**Total assets:** {total_assets}",
    "",
    "> This README is automatically generated.",
    "",
    "---",
    "",
    *sections,
]

(ROOT / "README.md").write_text(
    "\n".join(content) + "\n",
    encoding="utf-8"
)

print(f"README updated with {total_assets} assets.")
