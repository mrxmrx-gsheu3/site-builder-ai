#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if ! command -v python3 >/dev/null 2>&1; then
  pkg update -y && pkg install -y python
fi
echo "=== Starlake Site Studio (Termux) ==="
echo "1) Open Live Site Studio UI (http://127.0.0.1:8788)"
echo "2) Create a new site"
echo "3) List all sites"
read -r -p "Choose [1-3]: " CHOICE
case "$CHOICE" in
  1) python3 "$ROOT/scripts/site_studio.py" ;;
  2)
    read -r -p "Site name (e.g. starlake-app): " SNAME
    read -r -p "Template (landing/saas/portfolio/links) [landing]: " STPL
    read -r -p "Custom domain optional (e.g. www.starlake.com): " SDOM
    python3 "$ROOT/scripts/site_builder.py" create "$SNAME" --template "${STPL:-landing}" --domain "$SDOM" --owner Starlake
    ;;
  3) python3 "$ROOT/scripts/site_builder.py" list ;;
  *) echo "Cancelled." ;;
esac
