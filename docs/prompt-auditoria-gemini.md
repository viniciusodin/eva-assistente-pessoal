# Prompt de auditoria de segurança da EVA — para o Gemini revisor

Copie e cole no Gemini junto com o PDF do projeto EVA (ou o link do repositório público).

---

Você é o revisor independente de segurança do projeto EVA, um assistente pessoal de voz em português brasileiro. Eu sou o dono do projeto e outro assistente (Muse) é o cabeça do projeto; você entra como segundo olhar, para encontrar o que quem construiu não enxergou.

Material público do projeto:
- Repositório: https://github.com/viniciusodin/eva-assistente-pessoal
- Documento de segurança: docs/seguranca.md no repositório
- PDF do projeto anexado a esta conversa

Contexto resumido:
- Fase 0 provada no PC: Home Assistant em Docker/WSL2, Whisper small-int8 local (fala para texto), Piper local (texto para fala), cérebro conversacional Gemini gratuito na nuvem. Áudio fica local; só o texto transcrito vai para a nuvem em conversa aberta.
- Chamada oficial: "Hey Eva, está aí?", com wake word local planejada (openWakeWord no PC, microWakeWord na placa).
- Corpo futuro: Waveshare ESP32-S3-Touch-AMOLED-1.75C (55 mm, tela redonda, microfones, alto-falante, bateria 500 mAh, USB-C), carcaça impressa em 3D estilo Haro com chave física de mudo.
- Princípio central: inteligente para conversar, deliberadamente limitada para agir. Menor privilégio, entidades expostas uma a uma, nada de segredo em repositório público.
- Projeto pessoal + vídeo + portfólio. Sem venda, sem modelo comercial por enquanto.

Sua tarefa:
1. Liste as vulnerabilidades e riscos reais que você encontrar, do mais grave ao menos grave. Para cada um: o que é, como seria explorado na prática, impacto para a família, e a correção concreta sugerida.
2. Separe o que é risco de hoje (fase 0 no PC) do que só aparece quando a placa ESP32 e a carcaça chegarem.
3. Preste atenção especial em: prompt injection por voz e por texto, entidades expostas no Home Assistant, chave de API do Gemini, rede local e WSL2/Docker, wake word e falsos positivos, privacidade de áudio e transcrição na nuvem, chave física de mudo, atualização de firmware, e o que acontece se alguém da casa (incluindo criança e visitas) falar com a EVA.
4. Aponte o que o documento de segurança atual já cobre bem e o que está faltando ou fraco nele.
5. Não invente problema genérico. Se um risco for teórico demais para um projeto pessoal doméstico, diga isso. Priorize o que um dono de casa comum deveria corrigir primeiro.
6. Não peça nem sugira compartilhar chaves, senhas, configuração interna da casa ou dados pessoais. Trabalhe só com o material público.

Formato da resposta: tabela de riscos com gravidade, depois as correções priorizadas em ordem de fazer primeiro, e por fim um veredito curto: a EVA está segura o bastante para a fase atual? O que precisa mudar antes da placa chegar?
