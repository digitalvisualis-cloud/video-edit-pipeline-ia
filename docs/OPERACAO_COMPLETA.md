# Operacao Completa

Este documento descreve exatamente a operacao que deve ser repetida para outros videos.

## 1. Baixar Fonte

Use `yt-dlp`, mas normalize para codec de edicao:

```bash
python3 scripts/youtube_to_edit_codec.py "URL_DO_YOUTUBE" --out-dir projeto/fontes --codec h264
```

## 2. Conferir Codec

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,pix_fmt,width,height -of default=noprint_wrappers=1 projeto/fontes/video_editavel_h264.mp4
```

Esperado:

```text
codec_name=h264
pix_fmt=yuv420p
```

## 3. Criar Mapa De Cortes

Use `templates/cuts.yml`.

Cada corte precisa de:

- `name`
- `start`
- `end`
- `reason`

## 4. Gerar Pacote

```bash
python3 scripts/build_edit_package.py \
  --source projeto/fontes/video_editavel_h264.mp4 \
  --cuts projeto/cuts.yml \
  --out-dir projeto/entrega_editavel
```

## 5. Validar Por Transcricao

```bash
bash scripts/transcribe_final_cut.sh \
  projeto/entrega_editavel/referencia/referencia_render.mp4 \
  projeto/entrega_editavel/transcricao
```

Leia a transcricao e procure:

- frase cortada;
- sujeito faltando;
- emenda sem contexto;
- fechamento incompleto.

## 6. Entregar Para Editor

Final Cut:

```text
xml/FinalCut_IMPORTAR.fcpxml
```

Premiere:

```text
xml/Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml
```

Se pedir relink, apontar para o video completo original.
