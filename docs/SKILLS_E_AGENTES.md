# Skills E Agentes Recomendados

Este repositorio inclui uma skill principal e uma skill legada:

```text
skills/video-edit-pipeline-ia/SKILL.md
skills/revops-video-pipeline/SKILL.md
```

Instale a principal com:

```bash
npx skills add digitalvisualis-cloud/video-edit-pipeline-ia --skill video-edit-pipeline-ia
```

Na maquina de edicao, instale tambem o conjunto HyperFrames:

```bash
npx --yes skills add heygen-com/hyperframes --all
```

Ela deve ser a primeira skill chamada quando a tarefa for:

- baixar video;
- transcrever;
- revisar narrativa;
- cortar video longo;
- exportar Final Cut/Premiere;
- gerar pacote editavel para ilha.

## Skills Complementares

Estas skills podem ajudar quando estiverem instaladas no ambiente do agente:

### `talking-head-recut`

Use apenas quando o pedido for empacotar um talking head com cards, lower thirds, graficos ou overlays.

Nao use quando o cliente pedir apenas corte limpo.

### `embedded-captions`

Use quando o pedido for legendar o video com falas na tela.

Nao use quando o cliente pediu timeline limpa para editor colocar legenda depois.

### `hyperframes`

Use quando o pedido incluir motion, cards, render programatico ou video com composicao HTML.

Nao e necessario para gerar o pacote editavel basico de Final Cut/Premiere.

### `media-use`

Use quando precisar buscar ou gerar B-roll, trilha, SFX, imagem ou assets.

Nao use no primeiro corte limpo, a menos que o cliente peça acabamento.

## Ordem Recomendada De Agentes

Para repetir esta operacao:

1. Agente principal: le `docs/AGENTE_PRINCIPAL.md`, entende cliente, video e entrega.
2. `video-edit-pipeline-ia`: executa o fluxo tecnico/editorial completo.
3. Agente de pesquisa/transcricao: identifica os melhores trechos.
4. Agente de revisao fria: le a transcricao final e aponta cortes ruins.
5. Agente tecnico: gera XML/FCPXML/Premiere e valida codec.

## Prompt Para Chamar O Agente

```text
Use a skill video-edit-pipeline-ia.
Antes de executar, faca as perguntas iniciais de docs/PERGUNTAS_INICIAIS.md.
Receba este video/link, baixe ou prepare em H.264, transcreva, monte um corte limpo de X a Y minutos, valide por transcricao real, e entregue pacote editavel para Final Cut Pro atual e Premiere Pro.
Nao adicione GC, card, legenda, contador ou lower-third, a menos que eu peça acabamento.
```

## Quando O Cliente Reclamar Do Corte

Se o cliente disser que cortou antes da fala final, que sobrou fala, ou que a transicao ficou sem contexto:

1. Transcreva o render final.
2. Leia o trecho problemático.
3. Compare com o mapa de cortes.
4. Ajuste entrada/saida no `cuts.yml`.
5. Gere nova versao.
6. Valide de novo por transcricao.
