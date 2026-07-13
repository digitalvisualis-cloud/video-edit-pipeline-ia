# Premiere Pro

## Melhor Jeito De Importar

Use o XML gerado especificamente para Premiere:

```text
xml/Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml
```

Passo a passo:

1. Abra o Premiere Pro.
2. Crie um projeto novo.
3. Va em `File > Import...`.
4. Selecione o XML.
5. Se pedir relink, aponte para o video completo original.
6. Abra a sequence importada.
7. Compare com `referencia/referencia_render.mp4`.

## Codec Da Fonte Completa

O XML deve usar o video completo como fonte e aplicar os cortes por timecode. Se o download vier em AV1 ou VP9, transcodifique o arquivo completo para H.264/H.265 antes de gerar o XML. Nao resolva incompatibilidade de codec trocando a fonte por clipes recortados.

## Estrutura Esperada

```text
entrega/
├── fonte/
│   └── video_original_completo_H264.mp4
├── xml/
│   └── Premiere_IMPORTAR_ORIGINAL_TIMECODES.xml
└── referencia/
    └── referencia_render.mp4
```
