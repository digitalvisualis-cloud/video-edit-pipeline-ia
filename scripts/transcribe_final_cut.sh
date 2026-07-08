#!/usr/bin/env bash
set -euo pipefail

VIDEO="${1:?Informe o video final}"
OUT_DIR="${2:?Informe a pasta de saida}"
MODEL="${3:-models/whisper/ggml-large-v3.bin}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg nao encontrado"
  exit 1
fi

if ! command -v whisper-cli >/dev/null 2>&1; then
  echo "whisper-cli nao encontrado"
  exit 1
fi

if [ ! -f "$MODEL" ]; then
  echo "Modelo Whisper nao encontrado: $MODEL"
  echo "Baixe um modelo whisper.cpp .bin e informe o caminho como terceiro argumento."
  exit 1
fi

mkdir -p "$OUT_DIR"
ffmpeg -hide_banner -loglevel error -y -i "$VIDEO" -vn -ac 1 -ar 16000 "$OUT_DIR/audio.wav"
whisper-cli -m "$MODEL" -f "$OUT_DIR/audio.wav" -l pt -otxt -of "$OUT_DIR/transcricao_real"

