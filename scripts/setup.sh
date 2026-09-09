#!/usr/bin/env bash
# Zero-to-running setup for either collaborator.
# Safe to re-run. See docs/collaboration.md for the full picture.
set -euo pipefail

cd "$(dirname "$0")/.."

echo "=== Personal Research Intelligence — setup ==="

# 1. Secrets
if [ ! -f .env ]; then
  cp .env.example .env
  echo "  Created .env from .env.example — fill in your API keys before running anything."
fi

# 2. Python environment (requirements.txt lands in Phase 2)
if command -v python3 >/dev/null 2>&1; then
  python3 -m venv venv
  # shellcheck disable=SC1091
  source venv/bin/activate
  python -m pip install --upgrade pip
  if [ -f requirements.txt ]; then
    pip install -r requirements.txt
  else
    echo "  No requirements.txt yet (expected until Phase 2) — skipping pip install."
  fi
else
  echo "  python3 not found — install Python 3.11+ and re-run."
fi

# 3. Infrastructure
if command -v docker >/dev/null 2>&1; then
  echo "  Starting Qdrant + n8n via docker compose..."
  docker compose up -d
else
  echo "  docker not found — install Docker to run Qdrant and n8n locally."
fi

# 4. Local models (optional, lightweight tasks only)
if command -v ollama >/dev/null 2>&1; then
  echo "  Ollama found. Pull models when needed:  ollama pull mistral:7b"
else
  echo "  Ollama not installed — optional, only for local lightweight inference."
fi

echo "=== Done.  Qdrant: http://localhost:6333   n8n: http://localhost:5678 ==="
