# EVA — arquitetura e roadmap

## Princípio do projeto

Provar a experiência antes de comprar hardware.

A EVA nasceu como fase 0 no PC: se falar com ela não fosse útil e agradável no computador, não faria sentido gastar com placa, tela, bateria e carcaça.

## Camadas

### 1. Ouvido

Hoje: microfone do PC/navegador e Whisper local.

Futuro: microfones da placa ESP32-S3, com detecção de palavra de ativação e envio do áudio para o servidor da casa.

### 2. Cérebro local

Home Assistant interpreta comandos da casa e mantém as integrações.

Regra atual: comando local primeiro. A nuvem só entra quando o Home Assistant não resolve.

### 3. Cérebro conversacional

Google Gemini gratuito para perguntas abertas, com instruções em português brasileiro e respostas curtas para voz.

### 4. Boca

Piper local em português brasileiro. Voz atual: `pt_BR-faber-medium`.

### 5. Rosto e corpo

Planejado: Waveshare ESP32-S3-Touch-AMOLED-1.75C com bateria, tela redonda de 466 × 466 e carcaça impressa em 3D em partes, em PETG, com manutenção sem cola.

Requisitos da carcaça:

- janela redonda sem cobrir a área de toque;
- aberturas para os microfones;
- grade e espaço acústico para o alto-falante;
- acesso ao USB-C;
- ventilação;
- base estável e levemente inclinada;
- encaixe por parafusos, ímãs ou pressão removível;
- espaço interno para bateria;
- medição da placa real com paquímetro antes da impressão final;
- peça de teste barata antes da carcaça definitiva.

## Latência: onde estamos

Medições da fase 0 no PC atual:

- comando simples: 8–10 segundos;
- conversa aberta: 10–15 segundos;
- 4 núcleos visíveis no WSL2.

Próxima medição necessária: separar transcrição, chamada ao cérebro e síntese de voz. Sem isso, otimizar vira chute.

## Rust: hipótese, não decisão

A conversa com colegas levantou uma hipótese boa: usar Rust nas partes pesadas ao redor do Home Assistant.

Candidatos:

- transcrição em streaming;
- detecção de voz e palavra de ativação;
- pré-processamento de áudio;
- firmware do ESP32-S3;
- serviços pequenos com pouca memória.

Não é objetivo reescrever o Home Assistant nem perder suas integrações.

## Roadmap

### Fase 0 — PC, sem custo

- [x] Docker no WSL2
- [x] Home Assistant
- [x] Whisper local em português
- [x] Piper local em português
- [x] Pipeline de voz da EVA
- [x] Gemini como cérebro conversacional
- [x] Documento de segurança e privacidade
- [ ] Clima exposto para a EVA
- [ ] Medição de latência por etapa
- [ ] Voz feminina em português
- [ ] Vídeo 1 no Nerd de Gravata

### Fase 1 — corpo

- [ ] Revisão de segurança do dispositivo, rede e credenciais
- [ ] Comprar a Waveshare ESP32-S3-Touch-AMOLED-1.75C com bateria
- [ ] Firmware de áudio e tela
- [ ] Rostinho animado
- [ ] Carcaça 3D em partes
- [ ] Teste na sala, com a família

### Fase 2 — inteligência e presença

- [ ] Comandos úteis da casa
- [ ] Rotinas e lembretes por voz
- [ ] Presença sem câmera, se fizer sentido e com consentimento da família
- [ ] Serviços em Rust onde a medição mostrar ganho real
