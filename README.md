# Pipeline IA para Recorte Editavel de Videos

Kit operacional para transformar um video longo do YouTube, live, podcast ou entrevista em:

- corte limpo em MP4 para conferencia;
- timeline editavel no Final Cut Pro atual via FCPXML;
- timeline editavel no Premiere Pro via XML sobre a fonte completa;
- transcricao real para validar se os cortes fazem sentido;
- briefing claro para outro editor ou agente repetir a operacao.

Este repositorio nasceu da operacao feita no projeto Tropical Hub RevOps, mas foi organizado para ser reutilizavel em qualquer cliente.

## O Que Este Kit Resolve

O fluxo padrao e:

1. Baixar o video original.
2. Garantir codec de edicao: H.264 ou H.265. Evitar AV1/VP9 em MP4.
3. Transcrever o material.
4. Definir um mapa de cortes.
5. Renderizar uma referencia limpa, sem GC, sem tarjas, sem contagem e sem textos.
6. Validar o corte pela transcricao real do video final.
7. Exportar timeline editavel para Final Cut Pro e Premiere.
8. Entregar para a ilha/editor continuar com GC, b-roll, cor, audio e acabamento.

## Requisitos

Antes de rodar em uma maquina nova, leia:

- [Instalacao do ambiente](docs/INSTALACAO.md)

Resumo para macOS:

```bash
brew install ffmpeg yt-dlp whisper-cpp git gh python node
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
npx --yes skills add heygen-com/hyperframes --all
bash scripts/check_requirements.sh
```

Ferramentas usadas:

- `ffmpeg` e `ffprobe`: corte, transcode, conferencia de codec e render.
- `yt-dlp`: download do YouTube.
- `whisper-cli`: transcricao local opcional, mas recomendada para validacao.
- `git` e `gh`: versionamento e publicacao no GitHub.
- `PyYAML`: leitura dos mapas `.yml` de corte.
- `Node.js`, `npm` e `npx`: instalacao e execucao das skills de video.
- `HyperFrames`: composicao, motion, captions e acabamento programatico quando o pedido exigir.

## Regra Importante De Codec

Sempre confira o codec real do video baixado:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,pix_fmt,width,height -of default=noprint_wrappers=1 video.mp4
```

Para edicao, entregue H.264 ou H.265. Se o arquivo vier como `av1` ou `vp9`, transcoder antes:

```bash
ffmpeg -i original.mp4 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k editavel_h264.mp4
```

Isso evita o erro classico no Premiere: importa audio, mas nao aparece imagem.

## Uso Rapido

1. Crie um arquivo de cortes a partir do template:

```bash
cp templates/cuts.yml meu_projeto.cuts.yml
```

2. Baixe e normalize o video:

```bash
python3 scripts/youtube_to_edit_codec.py \
  "https://www.youtube.com/watch?v=VIDEO_ID" \
  --out-dir projetos/meu_video/fontes \
  --codec h264
```

3. Gere o pacote editavel:

```bash
python3 scripts/build_edit_package.py \
  --source projetos/meu_video/fontes/video_editavel_h264.mp4 \
  --cuts meu_projeto.cuts.yml \
  --out-dir entregas/meu_video
```

4. Se quiser validar por transcricao real:

```bash
bash scripts/transcribe_final_cut.sh \
  entregas/meu_video/referencia/referencia_render.mp4 \
  entregas/meu_video/transcricao
```

## Importar No Final Cut Pro Atual

Use:

```text
xml/FinalCut_IMPORTAR.fcpxml
```

No Final Cut:

1. `File > Import > XML...`
2. Escolha o `.fcpxml`.
3. Se pedir relink, aponte para a pasta `media`.

## Importar No Premiere Pro

Use:

```text
xml/Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml
```

No Premiere:

1. Abra um projeto novo.
2. `File > Import...`
3. Escolha o XML do Premiere.
4. Se pedir relink, aponte para o video completo original.
5. Abra a sequence importada.

O XML do Premiere usa os timecodes `in/out` do video completo original. O editor pode alongar, encurtar ou recuperar trechos sem ficar limitado a clipes previamente recortados.

## CapCut

CapCut nao tem um fluxo profissional e estavel equivalente a FCPXML/XML/EDL para reconstruir timeline editavel como Final Cut, Premiere ou DaVinci. Para CapCut, entregue o MP4 renderizado de referencia em H.264 e, se necessario, os clipes separados.

## Estrutura Do Repositorio

```text
.
├── AGENTS.md
├── README.md
├── docs/
├── examples/
├── scripts/
├── skills/
└── templates/
```

## Para Agentes IA

Instale a skill principal com:

```bash
npx skills add digitalvisualis-cloud/video-edit-pipeline-ia --skill video-edit-pipeline-ia
```

Leia `AGENTS.md` e `skills/video-edit-pipeline-ia/SKILL.md` antes de executar. A skill antiga `revops-video-pipeline` continua no repositorio por compatibilidade.

Documentos importantes:

- [Agente principal](docs/AGENTE_PRINCIPAL.md)
- [Perguntas iniciais do agente](docs/PERGUNTAS_INICIAIS.md)
- [Framework narrativo e marketing](docs/FRAMEWORK_NARRATIVO_MARKETING.md)
- [Caso real Tropical Hub RevOps](docs/CASE_TROPICAL_HUB_REVOPS.md)
- [Fluxo do editor ou agente](docs/FLUXO_DO_EDITOR.md)
- [Skills e agentes recomendados](docs/SKILLS_E_AGENTES.md)
- [Instalacao do ambiente](docs/INSTALACAO.md)
