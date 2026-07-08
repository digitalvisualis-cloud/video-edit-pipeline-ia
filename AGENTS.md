# Instrucoes Para Agentes

Voce esta operando um pipeline de recorte editavel para videos longos.

## Objetivo

Entregar um pacote que um editor consiga abrir no Final Cut Pro atual ou Premiere Pro e continuar a edicao.

O pacote precisa conter:

- video de referencia renderizado;
- mapa de cortes;
- transcricao validada, quando possivel;
- FCPXML para Final Cut;
- XML para Premiere;
- midias em codec compativel com edicao.

## Regras Obrigatorias

1. Nunca entregue MP4 com video em AV1 ou VP9 para edicao sem avisar e sem gerar alternativa H.264/H.265.
2. Antes de montar XML, rode `ffprobe` e confirme o codec.
3. Para Premiere, prefira clipes H.264 separados com handles e XML apontando para esses clipes.
4. Para Final Cut, FCPXML pode apontar para a midia completa.
5. Corte limpo significa: sem GC, sem lower-third, sem card, sem contador, sem legenda embutida.
6. Se o usuario pedir so corte, nao coloque graficos.
7. Sempre valide o corte final com transcricao real quando houver Whisper disponivel.
8. Se a transcricao revelar frase comida, sujeito faltando ou emenda sem sentido, revise os cortes.

## Checklist Editorial

- A abertura explica o tema sem depender do contexto anterior?
- Cada bloco entra com sujeito claro?
- O final da fala foi preservado?
- A transicao entre temas faz sentido?
- A tese fecha com uma frase forte?
- A duracao esta no intervalo pedido?
- A versao final esta em codec de edicao?

## Ferramentas

- `yt-dlp`: baixar fontes.
- `ffmpeg`: cortar, transcoder, concatenar.
- `ffprobe`: verificar codec, duracao e streams.
- `whisper-cli`: transcricao local.
- `scripts/build_edit_package.py`: gerar pacote editavel.

## Skills

Use primeiro:

- `skills/revops-video-pipeline/SKILL.md`

Leia tambem:

- `docs/AGENTE_PRINCIPAL.md`
- `docs/PERGUNTAS_INICIAIS.md`
- `docs/FRAMEWORK_NARRATIVO_MARKETING.md`
- `docs/CASE_TROPICAL_HUB_REVOPS.md`
- `docs/FLUXO_DO_EDITOR.md`
- `docs/SKILLS_E_AGENTES.md`

Se existirem no ambiente, skills como `talking-head-recut`, `embedded-captions`, `hyperframes` e `media-use` podem complementar o trabalho. Mas nao devem ser acionadas para adicionar grafico quando o pedido for apenas corte limpo.

## Saida Esperada

Responda ao usuario com:

- caminho da pasta final;
- caminho do ZIP, se existir;
- arquivo para importar no Final Cut;
- arquivo para importar no Premiere;
- observacoes de codec e relink.
