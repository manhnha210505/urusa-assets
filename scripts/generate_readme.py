
from pathlib import Path
from urllib.parse import quote
from html import escape

# ==========================================
# Configuration
# ==========================================

ROOT = Path(__file__).resolve().parent.parent

USERNAME = "manhnha210505"
REPOSITORY = "urusa-assets"
BRANCH = "main"

PAGES_URL = f"https://{USERNAME}.github.io/{REPOSITORY}"

RAW_URL = (
    f"https://raw.githubusercontent.com/"
    f"{USERNAME}/{REPOSITORY}/{BRANCH}"
)

EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".svg",
    ".ico",
    ".avif",
}

EXCLUDED_DIRECTORIES = {
    ".git",
    ".github",
    "scripts",
    "node_modules",
    "__pycache__",
    "venv",
    ".venv",
}

# ==========================================
# Asset Detection
# ==========================================

def is_image(path):
    return (
        path.is_file()
        and not path.is_symlink()
        and not path.name.startswith(".")
        and path.suffix.lower() in EXTENSIONS
    )


def is_valid_folder(path):
    return (
        path.is_dir()
        and not path.is_symlink()
        and not path.name.startswith(".")
        and path.name not in EXCLUDED_DIRECTORIES
    )


def get_images(folder):
    return sorted(
        [
            item for item in folder.iterdir()
            if is_image(item)
        ],
        key=lambda item: item.name.lower()
    )


def get_folders(folder):
    return sorted(
        [
            item for item in folder.iterdir()
            if is_valid_folder(item)
        ],
        key=lambda item: item.name.lower()
    )


def count_assets(folder):
    total = len(get_images(folder))

    for child in get_folders(folder):
        total += count_assets(child)

    return total


# ==========================================
# Asset Renderer
# ==========================================

def render_asset(image):
    relative_path = image.relative_to(ROOT).as_posix()

    encoded_path = quote(relative_path, safe="/")

    pages = f"{PAGES_URL}/{encoded_path}"
    raw = f"{RAW_URL}/{encoded_path}"

    return "\n".join([
        "<details>",
        f"<summary>{escape(image.name)}</summary>",
        "",
        f'<img src="{encoded_path}" width="200">',
        "",
        "**GitHub Pages URL**",
        "",
        "```text",
        pages,
        "```",
        "",
        "**Raw URL**",
        "",
        "```text",
        raw,
        "```",
        "",
        f"[Open Image]({pages}) | [Raw Image]({raw})",
        "",
        "</details>",
        "",
    ])


# ==========================================
# Recursive Folder Renderer
# ==========================================

def render_folder(folder, depth=0):
    total = count_assets(folder)

    lines = [
        "<details>",
        (
            f"<summary><b>{escape(folder.name)}</b>"
            f" ({total} assets)</summary>"
        ),
        "",
    ]

    folders = get_folders(folder)
    images = get_images(folder)

    # Render nested directories
    for child in folders:
        lines.append(
            render_folder(child, depth + 1)
        )

    # Render images in current directory
    for image in images:
        lines.append(render_asset(image))

    if total == 0:
        lines.extend([
            "*No assets available yet.*",
            "",
        ])

    lines.extend([
        "</details>",
        "",
    ])

    return "\n".join(lines)


# ==========================================
# README Generator
# ==========================================

def generate_readme():
    total = count_assets(ROOT)

    content = [
        "# Urusa Assets",
        "",
        "Official brand assets and media resources "
        "for Urusa Hideout and Urusa Hub.",
        "",
        f"**Total assets:** {total}",
        "",
        "> This README is automatically generated.",
        "",
        "## Usage",
        "",
        "1. Expand a folder.",
        "2. Select an image.",
        "3. Use the copy button to copy its URL.",
        "",
        "---",
        "",
        "## Asset Library",
        "",
    ]

    for folder in get_folders(ROOT):
        content.append(render_folder(folder))

    for image in get_images(ROOT):
        content.append(render_asset(image))

    content.extend([
        "---",
        "",
        "## Links",
        "",
        f"- [GitHub Repository]"
        f"(https://github.com/{USERNAME}/{REPOSITORY})",
        "",
        "---",
        "",
        "Maintained by Urusa Hideout.",
    ])

    readme = ROOT / "README.md"

    readme.write_text(
        "\n".join(content) + "\n",
        encoding="utf-8"
    )

    print(f"README updated successfully.")
    print(f"Total assets: {total}")


if __name__ == "__main__":
    generate_readme()
