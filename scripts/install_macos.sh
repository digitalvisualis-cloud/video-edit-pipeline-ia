#!/usr/bin/env bash
set -euo pipefail

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew nao encontrado."
  echo "Instale com:"
  echo '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
  exit 1
fi

brew install ffmpeg yt-dlp whisper-cpp git gh python node

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

npx --yes skills add heygen-com/hyperframes --all
npx hyperframes skills check || npx hyperframes skills update

bash scripts/check_requirements.sh
