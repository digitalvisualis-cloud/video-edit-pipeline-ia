# Instalacao Do Ambiente

Este projeto depende de algumas ferramentas locais. A maquina do editor/agente precisa instalar tudo antes de rodar o pipeline.

## macOS

### 1. Instalar Homebrew

Se ainda nao tiver Homebrew:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Depois confirme:

```bash
brew --version
```

### 2. Instalar ferramentas de video

```bash
brew install ffmpeg yt-dlp whisper-cpp git gh python
```

O que cada uma faz:

- `ffmpeg`: corta, converte codec, concatena e gera arquivos finais.
- `ffprobe`: vem junto com FFmpeg e confere codec/duracao.
- `yt-dlp`: baixa videos do YouTube e outras fontes.
- `whisper-cli`: vem do `whisper-cpp` e faz transcricao local.
- `git`: baixa e versiona este repositorio.
- `gh`: publica/baixa repositorios do GitHub.
- `python`: roda os scripts do pipeline.

### 3. Instalar dependencias Python

Dentro da pasta do repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Checar se esta tudo pronto

```bash
bash scripts/check_requirements.sh
```

Se aparecer algo como `MISSING`, instale a ferramenta indicada e rode de novo.

## Modelo Whisper

O `whisper-cli` precisa de um arquivo de modelo `.bin`.

Baixe um modelo do whisper.cpp, por exemplo `ggml-large-v3.bin`, ou use um modelo menor se a maquina for mais fraca.

Sugestao de pasta:

```bash
mkdir -p models/whisper
```

Depois coloque o arquivo aqui:

```text
models/whisper/ggml-large-v3.bin
```

Ao transcrever:

```bash
bash scripts/transcribe_final_cut.sh video_final.mp4 transcricao models/whisper/ggml-large-v3.bin
```

## Regra De Codec Para Baixar Video

Mesmo quando o arquivo baixado termina em `.mp4`, o codec de video pode ser `av1` ou `vp9`. Isso pode quebrar o Premiere.

Sempre baixe/preprare para edicao assim:

```bash
python3 scripts/youtube_to_edit_codec.py \
  "URL_DO_YOUTUBE" \
  --out-dir projeto/fontes \
  --codec h264
```

Resultado esperado:

```text
video_original.mp4
video_editavel_h264.mp4
info.json
```

## Windows E Linux

O pipeline foi escrito para ser simples, mas os comandos de instalacao variam.

Obrigatorio em qualquer sistema:

- FFmpeg com `ffmpeg` e `ffprobe` no PATH.
- yt-dlp no PATH.
- Python 3.10+.
- whisper.cpp/whisper-cli, se for validar por transcricao local.

