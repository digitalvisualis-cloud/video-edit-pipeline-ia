# Perguntas Iniciais Do Agente

Antes de executar, o agente principal deve fazer uma triagem curta para escolher o caminho certo.

Nao transforme isso em interrogatorio. Faca poucas perguntas, agrupadas, e siga com boas suposicoes quando o usuario nao souber responder.

## Perguntas Obrigatorias

### 1. Qual e o objetivo da entrega?

```text
Esse material e para corte limpo editavel, video finalizado com acabamento, legenda, recorte para social ou outro formato?
```

Caminhos:

- `corte limpo editavel`: nao adicionar GC, legenda, cards, contador ou motion.
- `video finalizado`: pode propor GC, b-roll, legendas, trilha, cor e acabamento.
- `social`: perguntar proporcao e duracao.
- `apenas transcricao/roteiro`: nao renderizar video sem confirmacao.

### 2. Qual formato de tela?

```text
Vai ser 16:9, 9:16, 4:5, quadrado ou quer manter o formato original?
```

Caminhos:

- `16:9`: YouTube, site, aula, webinar, entrega horizontal.
- `9:16`: Reels, TikTok, Shorts, Stories.
- `4:5`: feed de Instagram/LinkedIn.
- `original`: manter resolucao/aspecto da fonte.

Se for apenas timeline editavel para editor, pode manter 16:9/original e deixar o reframing para a ilha.

### 3. Onde sera publicado?

```text
Esse corte vai para YouTube, Instagram, TikTok, LinkedIn, anuncio, aula, landing page ou uso interno?
```

Isso define ritmo, duracao, legenda e densidade.

### 4. Duracao alvo?

```text
Qual faixa de duracao voce quer? Exemplo: 30-60s, 1-2min, 5-7min, 10min.
```

Se o usuario nao souber, sugerir:

- highlights: 30 a 90 segundos;
- social explicativo: 60 a 120 segundos;
- compilado de conteudo: 5 a 7 minutos;
- aula/trecho tecnico: manter conforme necessidade.

### 5. O agente deve entregar o que exatamente?

```text
Voce quer so MP4, timeline editavel para Final Cut/Premiere, roteiro com minutagem, transcricao, ou pacote completo?
```

Pacote completo recomendado:

- MP4 de referencia;
- FCPXML;
- XML Premiere sobre o video completo H.264/H.265, com cortes por timecode;
- mapa de cortes;
- transcricao real;
- instrucoes de importacao.

## Perguntas Condicionais

Faca estas apenas se fizer sentido.

### Se houver cliente/marca

```text
Qual cliente/marca e qual pasta/base devo consultar antes de cortar?
```

### Se houver identidade visual

```text
Tem manual de marca, fonte, cor, modelo de GC ou referencia visual?
```

### Se houver editor humano

```text
O editor vai finalizar em qual programa: Final Cut, Premiere, DaVinci ou outro?
```

### Se houver fala sensivel

```text
Tem algo que nao pode entrar no corte? Algum trecho proibido, dado sensivel ou assunto fora de escopo?
```

## Prompt De Triagem Pronto

```text
Antes de executar, preciso alinhar o caminho:

1. Objetivo: corte limpo editavel, video finalizado, social, roteiro/transcricao ou pacote completo?
2. Formato: 16:9, 9:16, 4:5, quadrado ou original?
3. Publicacao: YouTube, Instagram, TikTok, LinkedIn, anuncio, aula, landing page ou interno?
4. Duracao alvo?
5. Entrega: MP4, Final Cut, Premiere, mapa de cortes, transcricao ou tudo?

Se nao souber alguma resposta, eu sigo com a recomendacao mais segura para este material.
```

## Regras De Decisao

Se o usuario responder de forma incompleta:

- assuma `corte limpo editavel` quando ele falar em editor/ilha/XML/Premiere/Final Cut;
- assuma `H.264` para Premiere;
- assuma `FCPXML` para Final Cut atual;
- assuma `sem GC` quando ele pedir material para continuar edicao;
- assuma `validacao por transcricao` para cortes acima de 1 minuto;
- pergunte de novo apenas o que bloquear a execucao.
