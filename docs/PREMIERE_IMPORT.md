# Premiere Pro

## Melhor Jeito De Importar

Use o XML gerado especificamente para Premiere:

```text
xml/Premiere_IMPORTAR_H264_CLIPADO.xml
```

Passo a passo:

1. Abra o Premiere Pro.
2. Crie um projeto novo.
3. Va em `File > Import...`.
4. Selecione o XML.
5. Se pedir relink, aponte para a pasta `media`.
6. Abra a sequence importada.
7. Compare com `referencia/referencia_render.mp4`.

## Por Que Nao Usar O Original Direto

Videos baixados do YouTube podem vir em AV1 ou VP9 dentro de MP4. Alguns editores aceitam, outros importam so o audio. Por isso o pacote do Premiere usa clipes H.264.

## Estrutura Esperada

```text
entrega/
├── media/
│   ├── 01_abertura_H264.mp4
│   ├── 02_resultado_H264.mp4
│   └── ...
├── xml/
│   └── Premiere_IMPORTAR_H264_CLIPADO.xml
└── referencia/
    └── referencia_render.mp4
```

