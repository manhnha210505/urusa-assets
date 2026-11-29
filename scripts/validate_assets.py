
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
from xml.etree import ElementTree
import argparse
import re
import subprocess
import sys

# pyrefly: ignore [missing-import]
from PIL import Image


# ==================================================
# URUSA ASSETS - ASSET VALIDATOR V5.0
# ==================================================

ROOT = Path(__file__).resolve().parent.parent

WARNING_SIZE = 2 * 1024 * 1024
MAX_FILE_SIZE = 10 * 1024 * 1024

SUPPORTED_FORMATS = {
    ".png": "PNG",
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".webp": "WEBP",
    ".gif": "GIF",
    ".svg": "SVG",
    ".ico": "ICO",
    ".avif": "AVIF",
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

IGNORED_FILES = {
    ".gitkeep",
    ".gitignore",
    ".nojekyll",
}

KEBAB_CASE = re.compile(
    r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
)

ERRORS = []
WARNINGS = []


# ==================================================
# REPORTING
# ==================================================

def add_error(path, message):
    ERRORS.append((str(path), message))


def add_warning(path, message):
    WARNINGS.append((str(path), message))


def format_size(size):
    return f"{size / (1024 * 1024):.2f} MB"


# ==================================================
# GIT UTILITIES
# ==================================================

def git(*args):
    return subprocess.check_output(
        ["git", *args],
        cwd=ROOT,
    )


def get_baseline_files(base_ref):
    try:
        output = git(
            "ls-tree",
            "-r",
            "--name-only",
            "-z",
            base_ref,
        )
    except subprocess.CalledProcessError:
        raise RuntimeError(
            f"Cannot resolve baseline: {base_ref}. "
            "Fetch the remote branch first."
        )

    return {
        path
        for path in output.decode("utf-8").split("\0")
        if path
    }


def get_repository_files():
    output = git(
        "ls-files",
        "--cached",
        "--others",
        "--exclude-standard",
        "-z",
    )

    return sorted({
        path
        for path in output.decode("utf-8").split("\0")
        if path
    })


def is_asset_directory(path):
    parts = Path(path).parts[:-1]

    return bool(parts) and not any(
        part.startswith(".")
        or part in EXCLUDED_DIRECTORIES
        for part in parts
    )


def is_image_path(path):
    file = Path(path)

    return (
        file.suffix.lower() in SUPPORTED_FORMATS
        and (
            len(file.parts) == 1
            or is_asset_directory(path)
        )
    )


# ==================================================
# NAMING VALIDATION
# ==================================================

def validate_naming(file, relative, baseline):
    is_existing = relative in baseline

    report = (
        add_warning if is_existing else add_error
    )

    if not KEBAB_CASE.fullmatch(file.stem):
        report(
            relative,
            "File name must use lowercase kebab-case.",
        )

    if file.suffix != file.suffix.lower():
        report(
            relative,
            "File extension must be lowercase.",
        )

    parts = Path(relative).parts

    for index, folder in enumerate(parts[:-1]):
        if KEBAB_CASE.fullmatch(folder):
            continue

        prefix = "/".join(parts[:index + 1]) + "/"

        existing_folder = any(
            path.startswith(prefix)
            for path in baseline
        )

        folder_report = (
            add_warning
            if existing_folder
            else add_error
        )

        folder_report(
            relative,
            f"Invalid folder name: {folder!r}.",
        )


# ==================================================
# FILE SIZE VALIDATION
# ==================================================

def validate_size(file, relative):
    size = file.stat().st_size

    if size == 0:
        add_error(relative, "File is empty.")
        return False

    if size > MAX_FILE_SIZE:
        add_error(
            relative,
            f"File exceeds the 10 MB limit: "
            f"{format_size(size)}.",
        )
        return False

    if size > WARNING_SIZE:
        add_warning(
            relative,
            f"Consider optimizing this asset: "
            f"{format_size(size)}.",
        )

    return True


# ==================================================
# IMAGE VALIDATION
# ==================================================

def validate_svg(file):
    root = ElementTree.parse(file).getroot()

    if root.tag.split("}")[-1] != "svg":
        raise ValueError("Invalid SVG root element.")


def validate_image(file, relative):
    extension = file.suffix.lower()

    try:
        if extension == ".svg":
            validate_svg(file)
            return

        expected_format = SUPPORTED_FORMATS[extension]

        with Image.open(file) as image:
            actual_format = image.format

            if actual_format != expected_format:
                raise ValueError(
                    f"Expected {expected_format}, "
                    f"found {actual_format}."
                )

            image.verify()

        # Reopen and decode image data.
        with Image.open(file) as image:
            for frame in range(
                getattr(image, "n_frames", 1)
            ):
                image.seek(frame)
                image.load()

    except Exception as error:
        add_error(
            relative,
            f"Invalid or corrupted image: {error}",
        )


# ==================================================
# DUPLICATE DETECTION
# ==================================================

def calculate_hash(file):
    digest = sha256()

    with file.open("rb") as stream:
        for chunk in iter(
            lambda: stream.read(65536),
            b"",
        ):
            digest.update(chunk)

    return digest.hexdigest()


def validate_duplicates(hashes):
    for digest, files in hashes.items():
        if len(files) <= 1:
            continue

        add_warning(
            files[0],
            "Duplicate content detected: "
            + ", ".join(files),
        )


# ==================================================
# URL COMPATIBILITY
# ==================================================

def validate_removed_assets(baseline, current):
    removed = baseline - current

    for path in sorted(removed):
        if is_image_path(path):
            add_warning(
                path,
                "Published asset removed or renamed. "
                "Review existing URL dependencies.",
            )


# ==================================================
# REPOSITORY SCANNER
# ==================================================

def validate_repository(base_ref):
    baseline = get_baseline_files(base_ref)
    repository_files = get_repository_files()

    hashes = defaultdict(list)
    current = set()
    total_assets = 0

    for relative in repository_files:
        file = ROOT / relative

        if not file.exists() and not file.is_symlink():
            continue

        current.add(relative)

        if (
            file.name == ".DS_Store"
            or file.name.startswith("._")
        ):
            add_error(
                relative,
                "macOS system file detected.",
            )
            continue

        if not (
            is_asset_directory(relative)
            or is_image_path(relative)
        ):
            continue

        if file.name in IGNORED_FILES:
            continue

        if file.is_symlink():
            add_error(
                relative,
                "Symbolic links are not allowed.",
            )
            continue

        extension = file.suffix.lower()

        if extension not in SUPPORTED_FORMATS:
            add_error(
                relative,
                f"Unsupported asset format: "
                f"{extension or '(none)'}.",
            )
            continue

        total_assets += 1

        validate_naming(
            file,
            relative,
            baseline,
        )

        if not validate_size(file, relative):
            continue

        validate_image(file, relative)

        digest = calculate_hash(file)
        hashes[digest].append(relative)

    validate_duplicates(hashes)

    validate_removed_assets(
        baseline,
        current,
    )

    return total_assets


# ==================================================
# VALIDATION REPORT
# ==================================================

def print_report(total_assets):
    errors = list(dict.fromkeys(ERRORS))
    warnings = list(dict.fromkeys(WARNINGS))

    print("=" * 60)
    print("URUSA ASSETS - VALIDATION REPORT V5.0")
    print("=" * 60)

    if warnings:
        print("\n[WARNINGS]")

        for path, message in warnings:
            print(f"  - {path}")
            print(f"    {message}")

    if errors:
        print("\n[ERRORS]")

        for path, message in errors:
            print(f"  - {path}")
            print(f"    {message}")

    print("\n" + "=" * 60)
    print(f"Assets scanned : {total_assets}")
    print(f"Warnings       : {len(warnings)}")
    print(f"Errors         : {len(errors)}")

    if errors:
        print("Status         : FAILED")
    else:
        print("Status         : PASSED")

    print("=" * 60)

    return 1 if errors else 0


# ==================================================
# ENTRY POINT
# ==================================================

def main():
    parser = argparse.ArgumentParser(
        description="Validate Urusa brand assets."
    )

    parser.add_argument(
        "--base",
        default="origin/main",
        help="Git reference used as the baseline.",
    )

    args = parser.parse_args()

    try:
        total_assets = validate_repository(
            args.base
        )

        return print_report(total_assets)

    except (OSError, RuntimeError,
            subprocess.CalledProcessError) as error:
        print(f"Validation failed: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())