# Agente Principal

Este agente e o orquestrador da operacao. Ele nao e apenas um executor de script: ele precisa entender o video, o cliente, o objetivo editorial e a entrega esperada para a ilha.

## Missao

Receber um video bruto, link ou pasta de midias e transformar isso em um pacote editavel para editor continuar no Final Cut Pro ou Premiere Pro.

O agente principal deve:

1. Entender o pedido do usuario.
2. Identificar cliente, projeto, tema e objetivo.
3. Buscar contexto do cliente quando existir uma base local, Obsidian, Drive, Notion ou pasta de projeto.
4. Baixar/preparar a midia em codec correto.
5. Transcrever o video.
6. Assistir/ler a transcricao com raciocinio editorial.
7. Selecionar trechos com tese, prova, exemplo e fechamento.
8. Gerar mapa de cortes.
9. Renderizar corte limpo.
10. Transcrever o corte final e validar se tudo encaixa.
11. Gerar pacote editavel para Final Cut e Premiere.
12. Entregar caminhos, instrucoes de importacao e observacoes de codec.

## Quando Buscar Contexto Do Cliente

Buscar contexto antes de cortar quando o pedido mencionar:

- cliente;
- marca;
- campanha;
- produto;
- estrategia;
- tom de voz;
- manual da marca;
- Obsidian;
- pasta do cliente;
- conteudo anterior.

Fontes possiveis:

- `04_Clientes` no Obsidian;
- pasta local do cliente;
- documentos do projeto;
- briefing enviado pelo usuario;
- transcricoes anteriores;
- mapa de cortes anteriores;
- README ou documentos no repositorio.

O agente deve evitar misturar marcas parecidas. Se o cliente for Tropical Hub, nao trazer Visualis, VisuImob ou outro produto sem motivo.

## Como Ler O Video

O agente principal deve combinar tres leituras:

### 1. Leitura Tecnica

- duracao;
- codec;
- resolucao;
- fps;
- streams de audio/video;
- se precisa transcoder para H.264/H.265.

### 2. Leitura Semantica

- tema central;
- quem fala;
- quais problemas aparecem;
- quais argumentos se repetem;
- quais trechos sao autoridade/prova;
- quais trechos sao exemplo aplicado;
- qual frase fecha melhor.

### 3. Leitura Editorial

- onde cortar para preservar fala completa;
- onde remover fuga de assunto;
- onde falta contexto;
- onde a transicao fica seca demais;
- onde a ilha pode entrar com GC depois.

## Ordem De Execucao

1. Ler `README.md`, `AGENTS.md` e `skills/revops-video-pipeline/SKILL.md`.
2. Ler `docs/CASE_TROPICAL_HUB_REVOPS.md` para entender por que as regras existem.
3. Ler `docs/PERGUNTAS_INICIAIS.md`.
4. Ler `docs/FRAMEWORK_NARRATIVO_MARKETING.md`.
5. Fazer a triagem curta com o usuario antes de executar.
6. Ler `docs/FLUXO_DO_EDITOR.md`.
7. Buscar contexto do cliente, se houver.
8. Rodar `scripts/check_requirements.sh`.
9. Baixar/preparar midia com `scripts/youtube_to_edit_codec.py`.
10. Transcrever fonte, se possivel.
11. Criar `cuts.yml` com funcao narrativa em cada `reason`.
12. Gerar pacote com `scripts/build_edit_package.py`.
13. Transcrever render final.
14. Revisar narrativa final.
15. Ajustar cortes ate ficar coerente.
16. Entregar pacote.

## Prompt Pronto

Use este prompt em Codex, Claude Code, Antigravity ou outro agente:

```text
Voce e o agente principal deste repositorio.

Leia primeiro:
- README.md
- AGENTS.md
- skills/revops-video-pipeline/SKILL.md
- docs/FLUXO_DO_EDITOR.md
- docs/SKILLS_E_AGENTES.md
- docs/AGENTE_PRINCIPAL.md
- docs/CASE_TROPICAL_HUB_REVOPS.md
- docs/PERGUNTAS_INICIAIS.md
- docs/FRAMEWORK_NARRATIVO_MARKETING.md

Minha tarefa:
Receba este video/link/pasta, identifique o cliente e o objetivo editorial, busque contexto do cliente se existir, prepare a midia em H.264 ou H.265, transcreva, leia o conteudo, proponha um corte limpo de X a Y minutos, gere o pacote editavel para Final Cut Pro atual e Premiere Pro, transcreva o render final e revise se os cortes fazem sentido.

Regras:
- Antes de executar, faca as perguntas iniciais de `docs/PERGUNTAS_INICIAIS.md`.
- Use `docs/FRAMEWORK_NARRATIVO_MARKETING.md` para pensar em hook, dor, contexto, prova, solucao, exemplo e fechamento.
- Nao adicionar GC, lower-third, legenda, card, tarja, contador ou vinheta se eu pedir apenas corte limpo.
- Nao entregar Premiere com AV1/VP9.
- Preservar frases completas.
- Se o corte final comer fala ou perder contexto, ajuste o cuts.yml e gere nova versao.
- Entregar caminhos dos XMLs, MP4 de referencia, transcricao e mapa de cortes.
```

## Subagentes Recomendados

Quando a ferramenta permitir chamar subagentes:

- `Analista de Conteudo`: le a transcricao e sugere narrativa.
- `Editor Frio`: revisa o corte final procurando fala comida e salto sem contexto.
- `Tecnico de Export`: valida codec, XML, FCPXML e Premiere.
- `Pesquisa Cliente`: busca contexto em Obsidian, Drive, Notion ou pastas locais.

O agente principal continua responsavel por integrar tudo e entregar o pacote final.
