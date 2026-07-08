#!/usr/bin/env bash
set -euo pipefail

check_cmd() {
  local cmd="$1"
  if command -v "$cmd" >/dev/null 2>&1; then
    printf "OK      %s -> %s\n" "$cmd" "$(command -v "$cmd")"
  else
    printf "MISSING %s\n" "$cmd"
  fi
}

echo "== Ferramentas do sistema =="
check_cmd ffmpeg
check_cmd ffprobe
check_cmd yt-dlp
check_cmd whisper-cli
check_cmd python3
check_cmd git
check_cmd gh

echo
echo "== Python =="
python3 - <<'PY' || true
try:
    import yaml
    print("OK      PyYAML")
except Exception:
    print("MISSING PyYAML - rode: pip install -r requirements.txt")
PY

echo
echo "== Observacao =="
echo "Para Premiere, sempre use midia H.264/H.265. AV1/VP9 pode importar so audio."

