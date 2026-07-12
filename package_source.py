from pathlib import Path
import shutil
import zipfile

# Files/folders to include
INCLUDE = [
    "src",
    "tests",
    "pyproject.toml",
]

# Files/folders to exclude anywhere in the tree
EXCLUDE_DIRS = {
    ".venv",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    "data",
    ".git",
}

REPO_ROOT = Path.cwd()
TEMP_DIR = REPO_ROOT / "_share_temp"
ZIP_NAME = REPO_ROOT / "source_only.zip"


def should_skip(path: Path) -> bool:
    return any(part in EXCLUDE_DIRS for part in path.parts)


# Clean previous run
if TEMP_DIR.exists():
    shutil.rmtree(TEMP_DIR)

TEMP_DIR.mkdir()

# Copy requested files/folders
for item in INCLUDE:
    src = REPO_ROOT / item

    if not src.exists():
        print(f"Skipping missing: {item}")
        continue

    dst = TEMP_DIR / item

    if src.is_dir():
        shutil.copytree(
            src,
            dst,
            ignore=shutil.ignore_patterns(*EXCLUDE_DIRS),
        )
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

# Create zip
if ZIP_NAME.exists():
    ZIP_NAME.unlink()

with zipfile.ZipFile(ZIP_NAME, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in TEMP_DIR.rglob("*"):
        if path.is_file() and not should_skip(path):
            zf.write(path, path.relative_to(TEMP_DIR))

# Cleanup
shutil.rmtree(TEMP_DIR)

print(f"\nCreated: {ZIP_NAME}")
print(f"Size: {ZIP_NAME.stat().st_size / 1024:.1f} KB")