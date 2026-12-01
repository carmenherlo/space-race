#!/usr/bin/env bash
# Development server: the app run from your files on this computer, with the project's
# .venv (uv). Code changes (CSS, JS, Python) show up on reload.
#
# Usage: bash dev.sh   → http://localhost:8101/
#   the games from content/, your avatars and voice from data/
set -euo pipefail
cd "$(dirname "$0")"

case "${1:-}" in
  "") ;;
  -h | --help)
    sed -n '2,6p' "$0" | sed 's/^# \{0,1\}//'
    exit 0
    ;;
  *)
    echo "Unknown option: $1 (see: bash dev.sh --help)" >&2
    exit 1
    ;;
esac

if [ ! -x .venv/bin/uvicorn ]; then
  echo "No .venv: uv venv && uv pip install -r requirements.txt -r requirements-dev.txt" >&2
  exit 1
fi

port=8101
# Local secrets, such as SPACE_RACE_DEV_PASSWORD (the "Desarrollo" area): .env, not in git.
if [ -f .env ]; then set -a; . ./.env; set +a; fi
export SPACE_RACE_AVATARS=data/avatars
export SPACE_RACE_PROFILES=data/profiles.yaml
export SPACE_RACE_CACHE="${TMPDIR:-/tmp}/space-race-dev-cache"
export SPACE_RACE_VOICE_MODEL=data/voices/es_ES-sharvard-medium.onnx  # optional

# Address of this computer on the home network, so a tablet can open it too.
lan_ip=$(hostname -I 2>/dev/null | awk '{print $1}')
echo "Open http://localhost:$port/ (from a tablet: http://${lan_ip:-<this computer>}:$port/)"
# 0.0.0.0: reachable from the home network, not only from this computer.
exec .venv/bin/uvicorn app.main:app --reload --host 0.0.0.0 --port "$port"
