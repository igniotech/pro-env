
#!/usr/bin/env bash

set -e

REPOSITORY="igniotech/pro-env"
BRANCH="main"

TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

echo "Downloading Pro Env..."

ARCHIVE_URL="https://codeload.github.com/${REPOSITORY}/tar.gz/refs/heads/${BRANCH}"

mkdir -p "$TEMP_DIR/source"

curl -fsSL "$ARCHIVE_URL" -o "$TEMP_DIR/pro-env.tar.gz"

tar -xzf "$TEMP_DIR/pro-env.tar.gz" \
    -C "$TEMP_DIR/source" \
    --strip-components=1

INITIALIZER="$TEMP_DIR/source/project_environment_template_initializer.py"
TEMPLATES="$TEMP_DIR/source/templates"

if [[ ! -f "$INITIALIZER" || ! -d "$TEMPLATES" ]]; then
    echo "Error: Downloaded archive is missing required project files."
    exit 1
fi

# Find Python 3.10 or newer.
PYTHON=""

for CANDIDATE in python3 python; do
    if command -v "$CANDIDATE" >/dev/null 2>&1; then
        if "$CANDIDATE" -c \
            'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'
        then
            PYTHON="$CANDIDATE"
            break
        fi
    fi
done

if [[ -z "$PYTHON" ]]; then
    echo "Error: Python 3.10 or newer was not found."
    exit 1
fi

echo "Starting Pro Env initializer..."

"$PYTHON" "$INITIALIZER"
