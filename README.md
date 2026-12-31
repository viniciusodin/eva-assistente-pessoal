# EVA — Assistente Pessoal de Voz

A **EVA** é um assistente pessoal de voz em português brasileiro, construído em casa, em etapas e sem comprar hardware antes de provar a experiência.

O nome foi escolhido em referência à primeira mulher: o começo de tudo. A ideia é criar uma assistente própria, com personalidade, rodando o máximo possível localmente e, no futuro, com um corpo físico pequeno baseado em ESP32-S3 e tela redonda.

> Status atual: **fase 0 provada no PC**. A EVA já ouve em português, entende comandos locais, conversa com ajuda do Gemini, responde por voz, informa o clima e a palavra de ativação local foi validada no microfone do PC. O modelo personalizado "Hey Eva" está em treinamento.

## O que já foi feito

### Fase 0 — prova de conceito sem custo

Concluído em dezembro de 2026:

- Docker Engine e Docker Compose instalados no Ubuntu via WSL2.
- Três containers rodando localmente:
  - **Home Assistant** — orquestração, integrações e pipeline de voz.
  - **Whisper via Wyoming** — transcrição de voz para texto.
  - **Piper via Wyoming** — síntese de voz em português brasileiro.
- Home Assistant configurado em português, com telemetria desligada.
- Assistente criada com o nome **EVA** e definida como assistente preferida.
- Pipeline de voz em português funcionando de ponta a ponta: falar → transcrever → interpretar → responder em voz.
- Testes de modelos do Whisper:
  - `tiny-int8`: rápido, mas errava bastante o português.
  - `base-int8`: mais rápido que o small, mas ainda com erros.
  - `small-int8 --beam-size 1`: melhor equilíbrio encontrado; transcrição correta nos testes, com latência maior.
- Voz atual do Piper: `pt_BR-faber-medium` (masculina). Uma voz feminina em português é melhoria futura.
- Integração com **Google Gemini** como cérebro conversacional gratuito:
  - Comandos locais são processados primeiro pelo Home Assistant.
  - Perguntas abertas caem para o Google AI Conversation.
  - Modelo que funcionou nos testes: `gemini-3.5-flash-lite`.
  - Instruções próprias em português brasileiro: respostas curtas, diretas, simpáticas e adequadas para leitura em voz alta.
- A EVA já conversou em português com personalidade e humor.
- Entidade de clima exposta manualmente: a EVA responde a temperatura atual. Entidades expostas são escolhidas uma a uma, sem exposição automática de entidades novas.
- Pronúncia do nome corrigida nas instruções: escrever "Eva" com só a primeira letra maiúscula faz a voz falar o nome corretamente, em vez de ler "EVA" como sigla.
- Observação prática de microfone: fone de ouvido com microfone perto da boca deixa a transcrição mais rápida e precisa; ruído ambiente (ventilador, TV) piora tempo e acertos.

### Números reais dos testes

- PC com 4 núcleos visíveis no WSL2.
- Respostas simples: cerca de **8 a 10 segundos**.
- Conversa aberta com Gemini: cerca de **10 a 15 segundos** no retorno total.
- O gargalo atual é principalmente a transcrição local no PC, não a chamada ao Gemini.

Esses números são medições do ambiente atual, não promessas de desempenho.

### Palavra de ativação (wake word)

Chamada oficial definida: **"Hey Eva, está aí?"** — "Hey Eva" é a palavra de ativação local e "está aí?" é o comando seguinte.

Validado em 31/12/2026 no PC, com [`wakeword/teste_wakeword.py`](wakeword/teste_wakeword.py) e openWakeWord rodando 100% local:

- Ambiente Python isolado (venv) com `openwakeword`, `pyaudio` e `numpy`.
- Modelo pronto `hey_jarvis` detectado ao falar perto do microfone, com **0,97 de confiança**, sem enviar áudio para a nuvem.
- A detecção é praticamente instantânea; a espera de 10 a 15 segundos da conversa vem da transcrição, do cérebro e da síntese de voz, não da chamada.

O modelo personalizado `hey_eva.onnx` está sendo treinado com o notebook oficial do openWakeWord no Google Colab (GPU gratuita, amostras sintéticas; nenhuma gravação pessoal é enviada). O treino roda na nuvem, mas o modelo final roda localmente. Quando ele ficar pronto, basta trocar uma linha do script de teste.

## Arquitetura atual

```text
Microfone / navegador
        ↓
Home Assistant Assist
        ↓
Whisper (Wyoming) — voz → texto, local
        ↓
Home Assistant — comandos locais primeiro
        ↓  (se não resolver localmente)
Google Gemini — conversa aberta
        ↓
Piper (Wyoming) — texto → voz, local
        ↓
Alto-falante / navegador
```

### Privacidade

- O áudio é transcrito localmente pelo Whisper.
- A voz de resposta é gerada localmente pelo Piper.
- Quando a pergunta aberta vai para o Gemini, o **texto transcrito** é enviado para a nuvem do Google.
- Nenhuma chave de API, senha ou configuração pessoal faz parte deste repositório.
- As regras de permissão mínima, exposição de entidades, segredos e expansão segura estão em [`docs/seguranca.md`](docs/seguranca.md).

## Como rodar a fase 0

Pré-requisitos:

- Docker e Docker Compose.
- Um computador capaz de rodar Home Assistant, Whisper e Piper ao mesmo tempo.
- Navegador para acessar o Home Assistant.

Suba os serviços:

```bash
docker compose up -d
```

Depois acesse:

```text
http://localhost:8123
```

No Home Assistant:

1. Crie a conta local no primeiro acesso.
2. Adicione a integração **Wyoming Protocol** para o Whisper:
   - Host: `whisper`
   - Porta: `10300`
3. Adicione a integração **Wyoming Protocol** para o Piper:
   - Host: `piper`
   - Porta: `10200`
4. Crie um assistente de voz em português usando Whisper para fala-para-texto e Piper para texto-para-fala.
5. Opcional: conecte um agente conversacional, como o Google Gemini, mantendo comandos locais como preferência.

O arquivo [`compose.yaml`](compose.yaml) deste repositório reproduz a base usada na fase 0, sem segredos e sem dados pessoais.

## Especificações e decisões

| Item | Decisão atual |
|---|---|
| Nome | EVA |
| Idioma | Português brasileiro |
| Orquestração | Home Assistant |
| Transcrição | Whisper `small-int8`, `--beam-size 1`, local |
| Voz | Piper `pt_BR-faber-medium`, local |
| Cérebro conversacional | Google Gemini gratuito, com comandos locais primeiro |
| Ambiente da fase 0 | Docker no Ubuntu/WSL2 |
| Custo da fase 0 | R$ 0 em hardware e serviços |
| Hardware futuro | Waveshare ESP32-S3-Touch-AMOLED-1.75C com bateria |
| Tela futura | AMOLED redonda de 1,75", 466 × 466, sensível ao toque |
| Palavra de ativação | "Hey Eva", local com openWakeWord; modelo personalizado treinado, validação com voz real em andamento |
| Carcaça futura | Esfera mecha estilo Haro (Gundam), impressão 3D em partes, PETG, sem cola, com chave física de mudo |
| Modelo do projeto | Teste pessoal, vídeo no canal Nerd de Gravata e portfólio |

## Artes conceituais da carcaça

Conceitos visuais gerados com o Gemini a partir do briefing do projeto. A direção escolhida foi a esfera mecha estilo Haro (Gundam): corpo redondo, "orelhas"/antenas, tela redonda como rosto e pés de apoio. As imagens são referência de design; a modelagem 3D final será feita a partir das medidas reais da placa, em partes para impressão em PETG.

![Painel de conceitos de carcaça](docs/imagens/carcaca-conceitos-1.jpg)

![Painel de conceitos de carcaça, variações](docs/imagens/carcaca-conceitos-2.jpg)

![Conceito da carcaça Haro](docs/imagens/carcaca-haro-conceito.jpg)

![Carcaça Haro em movimento](docs/imagens/carcaca-haro.gif)

## Próximos passos

1. Concluir o treino do modelo `hey_eva.onnx` e validar a chamada "Hey Eva, está aí?" no PC.
2. Medir separadamente o tempo de transcrição, cérebro e síntese de voz.
3. Reduzir a latência com streaming, detecção de voz e ajustes de modelo.
4. Testar uma voz feminina em português para a EVA.
5. Gravar o primeiro vídeo do projeto no canal **Nerd de Gravata**.
6. Revisão de segurança com segundo olhar independente, usando só material público do repositório.
7. Avaliar Rust apenas nas partes pesadas ao redor do Home Assistant, sem perder as integrações prontas.
8. Comprar a placa ESP32-S3 somente depois da fase 0 consolidada.
9. Modelar e imprimir a carcaça Haro em partes, com medidas reais da placa.
10. Criar o rostinho animado na tela AMOLED.

## Ideia de evolução com Rust

Rust não será usado para reescrever o Home Assistant inteiro. A hipótese de evolução é manter o Home Assistant como centro das integrações e experimentar Rust onde ele pode ajudar de verdade:

- serviço de transcrição em streaming;
- detecção de palavra de ativação;
- pré-processamento de áudio;
- firmware da placa ESP32-S3;
- serviços pequenos com baixo uso de memória.

O objetivo é reduzir espera e consumo de recursos sem perder o ecossistema do Home Assistant.

## O que este projeto não é

- Não é um produto comercial neste momento.
- Não é uma cópia da Alexa.
- Não promete desempenho de assistente comercial na fase 0.
- Não guarda chaves, senhas ou dados pessoais no Git.

É um projeto pessoal de aprendizado, construção em público e portfólio — feito passo a passo, com números reais e sem fingir que já está pronto.
