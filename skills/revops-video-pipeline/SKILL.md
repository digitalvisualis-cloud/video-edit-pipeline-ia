---
name: revops-video-pipeline
description: Repete a operacao de baixar/transcrever/recortar um video longo e exportar pacote editavel para Final Cut Pro e Premiere Pro.
---

# RevOps Video Pipeline

Use esta skill quando o usuario pedir para transformar um video longo em corte limpo editavel, especialmente para conteudos de RevOps, HubSpot, podcast, live, webinar ou entrevista.

## Principio

O trabalho nao e "fazer um video bonito" direto. O trabalho e entregar uma ilha limpa e confiavel para o editor continuar.

## Fluxo

1. Baixe o video com `scripts/youtube_to_edit_codec.py`.
2. Confira o codec com `ffprobe`.
3. Transcreva a fonte, se necessario.
4. Monte um `cuts.yml` com os trechos escolhidos.
5. Gere o pacote com `scripts/build_edit_package.py`.
6. Transcreva o render final.
7. Revise se a narrativa encaixa.
8. Se houver frase comida, ajuste o mapa e gere nova versao.
9. Entregue Final Cut + Premiere.

## Criterios De Corte

- Preservar frases completas.
- Evitar comecar bloco com pronome sem referente.
- Evitar terminar bloco antes da palavra final.
- Cortar fugas de assunto, piadas internas e housekeeping.
- Manter autoridade: dados, exemplos, tese e fechamento.
- Se for RevOps, priorizar ferramenta versus resultado, operacao integrada, dados/contexto, IA, processo, pessoas e exemplo aplicado.

## Codec

Obrigatorio:

- H.264 ou H.265 para edicao.
- Nada de AV1/VP9 no pacote final do editor.

## Premiere

Para Premiere, gere clipes H.264 por trecho, com handles. Isso aumenta a chance de importar com video, audio e midias visiveis no projeto.

## Final Cut

Para Final Cut Pro atual, gere FCPXML. Se a midia ficar no mesmo caminho, ele relinka automaticamente; senao, aponte para a pasta `media`.

