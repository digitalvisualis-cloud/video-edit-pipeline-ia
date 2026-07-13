# Caso Real: Tropical Hub RevOps

Este repositorio foi criado depois de uma operacao real feita para Tropical Hub.

O objetivo era transformar uma live longa do YouTube sobre RevOps em um compilado de 5 a 7 minutos para edicao posterior.

## Pedido Original

O usuario pediu:

- assistir/ler o video;
- montar um compilado sobre RevOps;
- criar pasta de projeto no cliente Tropical Hub;
- entregar roteiro com minutagem;
- revisar se o texto encaixava;
- se estivesse certo, gerar video editado.

## Primeira Entrega E Problemas

A primeira versao ficou visualmente interessante, mas errada para a necessidade da ilha.

Problemas apontados pelo usuario:

1. Tinha contagem/timecode no comeco.
2. Tinha GC/texto demais na tela.
3. O cliente queria apenas o corte limpo para a ilha finalizar.
4. Um trecho marcado pelo cliente foi cortado antes da fala completar.
5. A fala final de outro bloco tambem foi comida.
6. Alguns cortes sobravam ou faltavam contexto.
7. Era permitido picotar mais, desde que mantivesse sentido sobre RevOps.

Regra criada a partir disso:

> Quando o pedido for corte limpo para editor, nao adicionar GC, card, legenda, contador ou grafismo. Entregar ilha limpa.

## Validacao Por Transcricao

O usuario perguntou se a versao final tinha sido transcrita de novo para conferir se fazia sentido.

Aprendizado:

> Nao basta montar o corte por minutagem. Depois de renderizar, e obrigatorio transcrever o video final e ler a narrativa real.

A transcricao revelou emendas ruins como:

- entrada sem sujeito;
- exemplo aplicado entrando sem ponte;
- fala final cortada;
- transicao que so parecia boa no mapa, mas soava ruim no video final.

## FireRed

O usuario pediu para chamar o FireRed para melhorar.

O agente FireRed revisou a narrativa e sugeriu uma versao mais limpa:

- menos trechos;
- duracao dentro de 5 a 7 minutos;
- fechamento do bloco tecnico em "servico com tecnologia";
- entrada mais limpa no exemplo aplicado;
- remocao da emenda ruim "do servico, campanha dessa".

Aprendizado:

> Um segundo agente pode revisar o corte como narrativa, nao como execucao tecnica.

## Versao Recomendada

A versao final recomendada foi a V7, porque:

- removeu contagem/timecode;
- removeu GC e cards;
- manteve sujeito completo no bloco do gestor;
- preservou a fala final;
- adicionou ponte curta para o exemplo de influencer/campanha;
- fechou com a tese "nao e mais tenha CRM/software; e consiga resultado";
- ficou dentro da faixa de tempo pedida.

## Export Editavel

O usuario perguntou se era possivel entregar algo para Final Cut, Premiere ou DaVinci continuar a edicao.

Aprendizado:

- Final Cut Pro atual: usar FCPXML.
- Premiere Pro: usar XML de intercambio apontando para a fonte completa em H.264/H.265 e aplicar cortes por timecode.
- DaVinci: EDL/XML pode ser fallback.
- CapCut: nao prometer reconstrucao de timeline editavel por XML.

## Problema Do Premiere

No Final Cut, o FCPXML abriu certo.

No Premiere, a primeira tentativa deu problemas:

- o XML apontava para pasta antiga;
- a midia nao apareceu corretamente no projeto;
- a timeline entrou com audio, mas sem imagem.

Diagnostico:

O video original baixado estava em AV1 dentro de MP4. O Premiere pode importar audio e falhar no video nesses casos.

Correcao:

- transcodificar o video completo para H.264;
- criar XML do Premiere apontando para essa fonte completa;
- aplicar cada corte pelos timecodes `in/out` do original;
- deixar midia visivel no projeto;
- incluir render de referencia para conferencia.

Regra criada:

> Todo video baixado para edicao deve ser checado com ffprobe e entregue em H.264 ou H.265. Nao entregar AV1/VP9 como fonte principal para Premiere.

## Estrutura Ideal De Entrega

```text
ENTREGA/
├── fonte/
│   └── video_original_completo_H264.mp4
├── xml/
│   ├── FinalCut_IMPORTAR.fcpxml
│   └── Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml
├── referencia/
│   └── referencia_render.mp4
├── docs/
│   ├── MAPA_CORTES.txt
│   └── transcricao_real.txt
└── LEIA-ME.md
```

## Regras Que Vieram Da Conversa

1. Ler o contexto do cliente antes de cortar.
2. Nao misturar clientes/marcas.
3. Entender a tese do video antes de escolher cortes.
4. Corte limpo nao leva grafismo.
5. Validar o render final por transcricao real.
6. Ajustar cortes quando a transcricao mostrar fala comida.
7. Final Cut usa FCPXML.
8. Premiere precisa de H.264/H.265 confiavel.
9. CapCut recebe render/clipes, nao timeline XML prometida.
10. O pacote deve ser claro para outro editor baixar e usar.
