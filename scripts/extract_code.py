#!/usr/bin/env python3
"""
Create a clean archive of the repository for architecture/code review.

Usage:
    python create_review_zip.py

Output:
    trading-os-review.zip
"""

from pathlib import Path
import zipfile

OUTPUT_FILE = "trading-os-review.zip"

# Directories to completely ignore
EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    ".pyright",
    ".idea",
    ".vscode",
    "build",
    "dist",
    ".tox",
    ".eggs",
    ".coverage",
    "htmlcov",
}

# File extensions to ignore
EXCLUDED_EXTENSIONS = {
    ".pyc",
    ".pyo",
    ".pyd",
    ".log",
}

# Individual files to ignore
EXCLUDED_FILES = {
    ".DS_Store",
    "Thumbs.db",
}

root = Path.cwd()

files_added = 0
bytes_added = 0

with zipfile.ZipFile(
    OUTPUT_FILE,
    "w",
    compression=zipfile.ZIP_DEFLATED,
    compresslevel=9,
) as archive:
    for path in root.rglob("*"):
        relative = path.relative_to(root)

        # Skip excluded directories
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue

        if not path.is_file():
            continue

        if path.name in EXCLUDED_FILES:
            continue

        if path.suffix in EXCLUDED_EXTENSIONS:
            continue

        archive.write(path, relative)

        files_added += 1
        bytes_added += path.stat().st_size

print("=" * 60)
print("Repository archive created successfully")
print("=" * 60)
print(f"Archive : {OUTPUT_FILE}")
print(f"Files   : {files_added}")
print(f"Size    : {bytes_added / (1024 * 1024):.2f} MB (uncompressed)")
print("=" * 60)
