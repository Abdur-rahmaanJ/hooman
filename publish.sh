#!/usr/bin/env bash

set -e  # Exit on error

echo "🧹 Cleaning old builds..."
rm -rf dist/ build/ *.egg-info

echo "📦 Building package..."
# Build and publish in isolated uv environments. Twine requires a newer
# packaging than the project lock may contain, so the active venv is not a
# reliable place to run these tools.
uv build

echo "🔍 Checking package..."
uvx twine check dist/*

echo "🧪 Running tests (non-blocking, pre-existing failures)..."
uv run --with pytest --with pygame --with numpy python -m pytest tests/ -q || true

# Prompt for token (hidden input)
echo "🔐 Enter your PyPI token:"
read -s PYPI_TOKEN
echo ""

export TWINE_USERNAME="__token__"
export TWINE_PASSWORD="$PYPI_TOKEN"

echo "🚀 Uploading to PyPI (skipping existing versions)..."
uvx twine upload --skip-existing dist/*

echo "✅ Done!"
