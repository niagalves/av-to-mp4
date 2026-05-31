# av-to-mp4

Uma ferramenta em Python via linha de comando (CLI) projetada para capturar áudio e vídeo diretamente de placas de captura (como gravadores de fita VHS/cassete), realizar o tratamento de áudio (redução de ruído de fundo) e sincronizar ambos em um arquivo final `.mp4` de alta qualidade.

## Funcionalidades

- **Captura de Vídeo Estável:** Utiliza `imageio` em paralelo com `OpenCV` para evitar perda de frames durante a digitalização.
- **Captura de Áudio em Tempo Real:** Gravação assíncrona utilizando `sounddevice` para garantir fidelidade sonora.
- **Denoising Integrado:** Processamento automático para remoção de chiados e ruídos estáticos analógicos clássicos (via `noisereduce`).
- **Muxing Automático:** Junta e converte os fluxos de áudio e vídeo tratados diretamente para o formato contêiner MP4 (`H.264` + `AAC`).
- **Limpeza Automática:** Remove todos os arquivos temporários pesados (`.wav` e arquivos de vídeo puros) após a renderização final com sucesso.
