
from pathlib import Path
from urllib.parse import quote
from html import escape


# ==================================================
# URUSA ASSETS - README GENERATOR V5.0
# ==================================================

ROOT = Path(__file__).resolve().parent.parent

USERNAME = "manhnha210505"
REPOSITORY = "urusa-assets"
BRANCH = "main"

TEMPLATE_FILE = ROOT / "README.template.md"
OUTPUT_FILE = ROOT / "README.md"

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
    ".vscode",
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
        f"<summary>🖼️ {escape(image.name)}</summary>",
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

    for child in get_folders(folder):
        children.append(render_folder(child))

    for image in get_images(folder):
        children.append(render_asset(image))

    if not children:
        children.append("*No assets available yet.*")

    body = "\n\n".join(children)

    return "\n".join([
        "<details>",
        (
            f"<summary>📁 "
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
# ASSET LIBRARY GENERATOR
# ==================================================

def generate_asset_library():
    sections = []

    for folder in get_folders(ROOT):
        sections.append(render_folder(folder))

    for image in get_images(ROOT):
        sections.append(render_asset(image))

    if not sections:
        return "*No assets available yet.*"

    return "\n".join(sections).strip()


# ==================================================
# TEMPLATE VALIDATION
# ==================================================

def load_template():
    if not TEMPLATE_FILE.is_file():
        raise FileNotFoundError(
            f"Template not found: {TEMPLATE_FILE}"
        )

    template = TEMPLATE_FILE.read_text(
        encoding="utf-8"
    )

    required_placeholders = [
        "{{TOTAL_ASSETS}}",
        "{{ASSET_LIBRARY}}",
    ]

    for placeholder in required_placeholders:
        if placeholder not in template:
            raise ValueError(
                f"Missing template placeholder: {placeholder}"
            )

    return template


# ==================================================
# README GENERATOR
# ==================================================

def generate_readme():
    total = count_assets(ROOT)

    template = load_template()

    asset_library = generate_asset_library()

    content = template.replace(
        "{{TOTAL_ASSETS}}",
        str(total),
    ).replace(
        "{{ASSET_LIBRARY}}",
        asset_library,
    )

    content = content.rstrip() + "\n"

    if OUTPUT_FILE.exists():
        current_content = OUTPUT_FILE.read_text(
            encoding="utf-8"
        )

        if current_content == content:
            print("README is already up to date.")
            return

    OUTPUT_FILE.write_text(
        content,
        encoding="utf-8",
    )

    print("=" * 55)
    print("Urusa Assets README Generator V5.0")
    print("=" * 55)
    print(f"Repository : {REPOSITORY}")
    print(f"Assets     : {total}")
    print(f"Template   : {TEMPLATE_FILE.name}")
    print(f"Output     : {OUTPUT_FILE.name}")
    print("Status     : SUCCESS")
    print("=" * 55)


# ==================================================
# ENTRY POINT
# ==================================================

if __name__ == "__main__":
    generate_readme()
