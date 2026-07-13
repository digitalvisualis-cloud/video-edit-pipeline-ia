# Plano Da Nova Skill Video Edit Pipeline IA

## Objetivo

Transformar o repositorio em um pacote instalavel por `npx skills add`, capaz de orientar uma IA e preparar uma maquina nova para recorte, transcricao, revisao, timelines editaveis e acabamento opcional com HyperFrames.

## Entrega Atual

- Publicar a skill principal `video-edit-pipeline-ia` sem remover a compatibilidade com `revops-video-pipeline`.
- Incluir na skill o fluxo completo, as regras de codec, os arquivos de entrega e os limites entre corte limpo e acabamento.
- Atualizar o instalador macOS para instalar Node/npm/npx e o pacote `heygen-com/hyperframes`.
- Verificar FFmpeg, FFprobe, yt-dlp, Whisper, Python, GitHub CLI, Node e HyperFrames.
- Documentar dependencias opcionais sem bloquear o fluxo principal.

## Proximas Etapas

1. Testar a instalacao da skill a partir do GitHub em uma pasta limpa.
2. Executar um teste curto com fonte H.264 e outro com fonte AV1/VP9.
3. Importar os XMLs gerados no Final Cut Pro e Premiere Pro atuais.
4. Adicionar testes automatizados para estrutura do pacote, codecs e integridade dos XMLs.
5. Reduzir duplicacao entre a documentacao do repositorio e a skill, mantendo a skill como contrato operacional principal.

## Criterios De Aceite

- `npx skills add digitalvisualis-cloud/video-edit-pipeline-ia --skill video-edit-pipeline-ia` encontra e instala a skill.
- `bash scripts/install_macos.sh` prepara uma maquina macOS nova sem etapas escondidas.
- `bash scripts/check_requirements.sh` mostra claramente o que esta pronto, ausente ou opcional.
- A timeline de Final Cut e a de Premiere apontam para a fonte completa em codec de edicao.
- O fluxo nao adiciona captions, motion ou graficos quando o pedido for corte limpo.
