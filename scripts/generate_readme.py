
from pathlib import Path
from urllib.parse import quote
from html import escape


# ==================================================
# CONFIGURATION
# ==================================================

ROOT = Path(__file__).resolve().parent.parent

USERNAME = "manhnha210505"
REPOSITORY = "urusa-assets"
BRANCH = "main"

PAGES_URL = (
    f"https://{USERNAME}.github.io/{REPOSITORY}"
)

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


# ==================================================
# ASSET DETECTION
# ==================================================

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
            item
            for item in folder.iterdir()
            if is_image(item)
        ],
        key=lambda item: item.name.lower(),
    )


def get_folders(folder):
    return sorted(
        [
            item
            for item in folder.iterdir()
            if is_valid_folder(item)
        ],
        key=lambda item: item.name.lower(),
    )


def count_assets(folder):
    total = len(get_images(folder))

    for child in get_folders(folder):
        total += count_assets(child)

    return total


def format_asset_count(total):
    unit = "asset" if total == 1 else "assets"
    return f"{total} {unit}"


# ==================================================
# MARKDOWN UTILITIES
# ==================================================

def indent_block(content):
    """
    Indent Markdown content using nested blockquotes.
    """

    return "\n".join(
        f"> {line}" if line else ">"
        for line in content.splitlines()
    )


# ==================================================
# ASSET RENDERER
# ==================================================

def render_asset(image):
    relative_path = image.relative_to(ROOT).as_posix()

    encoded_path = quote(
        relative_path,
        safe="/",
    )

    pages = f"{PAGES_URL}/{encoded_path}"
    raw = f"{RAW_URL}/{encoded_path}"

    body = "\n".join([
        f'<img src="{encoded_path}" width="240">',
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
        f"[Open Image]({pages})"
        f" | [Raw Image]({raw})",
    ])

    return "\n".join([
        "<details>",
        (
            f"<summary>"
            f"{escape(image.name)}</summary>"
        ),
        "",
        indent_block(body),
        "",
        "</details>",
        "",
    ])


# ==================================================
# RECURSIVE FOLDER RENDERER
# ==================================================

def render_folder(folder):
    total = count_assets(folder)

    children = []

    # Render nested directories
    for child in get_folders(folder):
        children.append(
            render_folder(child)
        )

    # Render images in the current directory
    for image in get_images(folder):
        children.append(
            render_asset(image)
        )

    # Handle empty directories
    if not children:
        children.append(
            "*No assets available yet.*"
        )

    body = "\n\n".join(children)

    return "\n".join([
        "<details>",
        (
            f"<summary>"
            f"<b>{escape(folder.name)}</b>"
            f" ({format_asset_count(total)})"
            f"</summary>"
        ),
        "",
        indent_block(body),
        "",
        "</details>",
        "",
    ])


# ==================================================
# README GENERATOR
# ==================================================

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
        "> [!NOTE]",
        "> This README is automatically generated.",
        "> Manual changes may be overwritten.",
        "",
        "---",
        "",
        "## Usage",
        "",
        "1. Expand a folder.",
        "2. Navigate to an image.",
        "3. Expand the image to preview it.",
        "4. Use the copy button to copy its URL.",
        "",
        "---",
        "",
        "## Asset Library",
        "",
    ]

    # Render root directories
    for folder in get_folders(ROOT):
        content.append(
            render_folder(folder)
        )

    # Render images located in the repository root
    for image in get_images(ROOT):
        content.append(
            render_asset(image)
        )

    content.extend([
        "---",
        "",
        "## Links",
        "",
        f"- [GitHub Repository]"
        f"(https://github.com/{USERNAME}/{REPOSITORY})",
        f"- [GitHub Pages]({PAGES_URL}/)",
        "",
        "---",
        "",
        "Maintained by **Urusa Hideout**.",
    ])

    readme = ROOT / "README.md"

    readme.write_text(
        "\n".join(content) + "\n",
        encoding="utf-8",
    )

    print("=" * 50)
    print("Urusa Assets README Generator")
    print("=" * 50)
    print(f"Repository : {REPOSITORY}")
    print(f"Assets     : {total}")
    print(f"Output     : {readme}")
    print("Status     : SUCCESS")
    print("=" * 50)


# ==================================================
# ENTRY POINT
# ==================================================

if __name__ == "__main__":
    generate_readme()
