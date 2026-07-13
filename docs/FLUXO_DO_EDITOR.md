# Fluxo Do Editor Ou Agente

Este e o passo a passo operacional para quem recebe um video bruto e precisa transformar em corte limpo editavel.

## 1. Receber O Material

O material pode chegar como:

- link do YouTube;
- arquivo MP4/MOV;
- pasta com midias;
- transcricao do cliente;
- minutagens marcadas pelo cliente.

Crie uma pasta por projeto:

```text
projetos/NOME_DO_PROJETO/
├── fontes/
├── roteiro/
├── edicao/
└── entregas/
```

## 2. Baixar Ou Preparar Fonte

Se for YouTube:

```bash
python3 scripts/youtube_to_edit_codec.py \
  "URL_DO_YOUTUBE" \
  --out-dir projetos/NOME_DO_PROJETO/fontes \
  --codec h264
```

Se for arquivo local, copie para `fontes/` e confira o codec:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,pix_fmt,width,height -of default=noprint_wrappers=1 fontes/video.mp4
```

Se aparecer `av1` ou `vp9`, gere versao H.264 antes de ir para Premiere.

## 3. Fazer Leitura Do Conteudo

O agente/editor precisa entender o material antes de cortar.

Checklist de leitura:

- Qual e a tese central?
- Quais trechos explicam melhor essa tese?
- Quais trechos sao contexto, prova, exemplo e fechamento?
- O cliente marcou alguma minutagem obrigatoria?
- Existe trecho em que o corte anterior comeu fala ou contexto?

## 4. Transcrever

Quando houver Whisper local:

```bash
bash scripts/transcribe_final_cut.sh \
  fontes/video_editavel_h264.mp4 \
  projetos/NOME_DO_PROJETO/transcricao \
  models/whisper/ggml-large-v3.bin
```

Se ainda nao houver modelo Whisper, siga `docs/INSTALACAO.md`.

## 5. Montar O Mapa De Cortes

Copie o template:

```bash
cp templates/cuts.yml projetos/NOME_DO_PROJETO/cuts.yml
```

Cada corte precisa responder:

- por que entra;
- por que sai;
- se a frase ficou completa;
- se o trecho ajuda a narrativa.

## 6. Gerar Pacote Editavel

```bash
python3 scripts/build_edit_package.py \
  --source projetos/NOME_DO_PROJETO/fontes/video_editavel_h264.mp4 \
  --cuts projetos/NOME_DO_PROJETO/cuts.yml \
  --out-dir projetos/NOME_DO_PROJETO/entregas/pacote_editavel
```

## 7. Validar O Render

Transcreva o render final e leia:

```bash
bash scripts/transcribe_final_cut.sh \
  projetos/NOME_DO_PROJETO/entregas/pacote_editavel/referencia/referencia_render.mp4 \
  projetos/NOME_DO_PROJETO/entregas/pacote_editavel/transcricao_final \
  models/whisper/ggml-large-v3.bin
```

Procure:

- corte com palavra faltando;
- entrada sem sujeito;
- exemplo entrando sem contexto;
- fechamento interrompido;
- transicao confusa.

Se encontrar problema, ajuste o `cuts.yml` e gere novamente.

## 8. Entregar Para Ilha

Final Cut:

```text
xml/FinalCut_IMPORTAR.fcpxml
```

Premiere:

```text
xml/Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml
```

Referencia:

```text
referencia/referencia_render.mp4
```

## Regra De Ouro

Se o cliente pediu corte limpo, nao coloque GC, card, legenda, countdown, tarja ou motion. A ilha faz isso depois.
