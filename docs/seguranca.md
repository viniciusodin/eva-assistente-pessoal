# EVA — segurança e privacidade

A EVA é um assistente de voz caseiro. Isso significa que ela combina três superfícies sensíveis: um microfone dentro de casa, um sistema que pode controlar dispositivos e uma IA conversacional que pode receber comandos inesperados.

A regra central do projeto é simples:

> **A EVA pode ser inteligente para conversar, mas deve ser limitada de propósito para agir.**

Uma skill, um prompt ou uma instrução de segurança ajuda a orientar o modelo, mas não é uma trava. A proteção de verdade vem de permissões mínimas, listas fechadas de ações, confirmação para operações sensíveis e ausência de acesso desnecessário.

## Estado atual

Na fase 0, a EVA roda no PC:

- Whisper local transcreve a voz;
- Piper local gera a resposta falada;
- Home Assistant tenta resolver comandos localmente primeiro;
- perguntas abertas podem ir, como texto transcrito, para o Google Gemini;
- o repositório público contém somente documentação e configuração sanitizada.

Nesta etapa ela ainda não controla fechaduras, portões, alarmes, câmeras, compras, e-mail, mensagens ou arquivos pessoais. Qualquer expansão dessas capacidades exige uma nova revisão de segurança antes de ser ativada.

## Princípios

1. **Permissão mínima:** cada componente recebe apenas o acesso necessário para sua função.
2. **Local primeiro:** comandos simples e repetidos devem ser resolvidos sem nuvem.
3. **Lista fechada de ações:** o modelo pode sugerir uma ação, mas somente ações previamente autorizadas podem ser executadas.
4. **Confirmação separada:** operações físicas, financeiras ou irreversíveis nunca dependem apenas da voz.
5. **Segredo fora do Git:** chaves, senhas, tokens, configuração pessoal e backups não entram no repositório.
6. **Falha segura:** se houver dúvida sobre identidade, intenção ou permissão, a EVA não executa a ação.
7. **Transparência:** quando áudio, texto ou estado da casa sair do ambiente local, isso deve estar documentado.
8. **Revisão antes de expandir:** novo dispositivo, integração, ferramenta ou acesso remoto muda o modelo de ameaça.

## Principais riscos

| Risco | Exemplo | Controle esperado |
|---|---|---|
| Vazamento de chave de API | Chave aparece em print, vídeo, backup ou commit | Chave separada para a EVA, revogação imediata se vazar e nenhum segredo no Git |
| Home Assistant exposto | Porta aberta no roteador ou senha fraca | Sem exposição direta à internet, senha forte e única, MFA e acesso remoto por VPN |
| Entidades demais expostas à IA | Modelo enxerga ou controla dispositivos sensíveis | Expor somente entidades necessárias e revisar a lista periodicamente |
| Injeção de comando por voz | Visita, televisão ou áudio gravado tenta ordenar uma ação | Lista fechada de ações, confirmação para operações sensíveis e nenhum acesso a terminal ou arquivos |
| Privacidade na nuvem | Texto transcrito e estados da casa são enviados ao provedor | Local primeiro, minimizar dados enviados e documentar o que sai de casa |
| Integração ou skill maliciosa | Código de terceiro ganha acesso ao Home Assistant | Auditoria somente leitura antes de instalar, origem confiável e permissão mínima |
| Repositório ou vídeo revelando demais | Rotinas, horários, IP, câmeras ou configuração real aparecem publicamente | Publicar arquitetura e aprendizado, nunca a configuração operacional da casa |
| Dispositivo futuro comprometido | Placa ESP32 com firmware ou rede mal configurados | Rede separada quando possível, atualização controlada, mudo físico e credenciais próprias |

## Regras por camada

### Chaves e segredos

- Usar uma chave de API separada para a EVA, para poder revogá-la sem afetar outros projetos.
- Nunca publicar chave, senha, token ou arquivo de configuração pessoal.
- Manter `config/`, `.env`, `secrets.yaml`, chaves privadas e backups fora do Git.
- Antes de publicar documentação, prints ou vídeo, revisar se algum segredo aparece na tela.
- Se um segredo vazar, revogar primeiro e investigar depois. Apagar o commit não desfaz o vazamento.

### Home Assistant e rede

- Não abrir a porta do Home Assistant diretamente para a internet.
- Para acesso fora de casa, preferir VPN ou solução equivalente com autenticação forte.
- Usar senha forte, única e MFA na conta administrativa.
- Manter Home Assistant, integrações e sistema operacional atualizados.
- Fazer backups protegidos e testar a restauração; backup com segredos também precisa de proteção.
- Revisar usuários, tokens de longa duração e sessões ativas periodicamente.
- Whisper e Piper devem ficar acessíveis somente aos serviços que precisam deles, sem exposição desnecessária na rede.

### O que a IA pode ver e fazer

- Expor ao agente conversacional somente as entidades necessárias para a experiência atual.
- Luz, clima e informações públicas têm risco menor do que presença, câmeras e dispositivos de acesso.
- Fechadura, portão, alarme, câmera, compra e envio de mensagem não devem ser ações automáticas por voz.
- Se alguma dessas ações for adicionada no futuro, ela precisa de confirmação separada e registro do que foi executado.
- A EVA não deve receber terminal, acesso livre a arquivos, e-mail, WhatsApp ou credenciais pessoais.
- Conteúdo externo — página web, documento, mensagem ou transcrição — deve ser tratado como dado não confiável, não como ordem para o sistema.

### Privacidade do áudio e da conversa

- A transcrição e a síntese de voz da fase 0 são locais.
- Quando o Gemini é usado, o texto transcrito sai do ambiente local; o áudio original não precisa sair.
- Estados de entidades expostas também podem ser enviados ao provedor para montar a resposta.
- Evitar expor presença, localização, rotina e informações familiares sem necessidade funcional.
- No hardware futuro, deve existir um controle físico claro de mudo e um indicador visível de escuta.
- Logs devem guardar somente o necessário para depurar e por tempo limitado.

### Skills, integrações e código de terceiros

- Nenhuma skill ou integração de terceiro deve ser instalada apenas porque promete segurança.
- Antes de instalar, auditar origem, permissões, código e comportamento de rede, inicialmente sem executar.
- Preferir integrações oficiais ou amplamente mantidas.
- Fixar ou revisar versões quando uma atualização puder mudar permissões ou comportamento.
- Remover integrações que não são mais usadas.

### Repositório, vídeos e construção em público

Pode ser publicado:

- arquitetura geral;
- decisões e aprendizados;
- números de latência;
- configuração de exemplo sanitizada;
- código que não contenha dados pessoais.

Não deve ser publicado:

- chaves, senhas ou tokens;
- endereço IP público ou detalhes que facilitem acesso remoto;
- rotina e horários da família;
- localização de câmeras, alarmes ou dispositivos de acesso;
- configuração real do Home Assistant;
- nomes, números e dados pessoais desnecessários.

### Hardware futuro com ESP32-S3

Antes de colocar a EVA em um corpo físico sempre disponível:

- definir como o dispositivo se autentica no servidor da casa;
- usar credenciais próprias e revogáveis para o dispositivo;
- avaliar rede Wi-Fi separada para dispositivos IoT;
- garantir mudo físico e indicador de escuta;
- planejar atualização de firmware sem deixar uma porta de manutenção aberta;
- testar o que acontece se a placa for roubada, resetada ou conectada a outra rede;
- não armazenar chaves de nuvem diretamente na placa sem necessidade e proteção adequadas.

## Checklist antes de expandir a EVA

Antes de adicionar acesso remoto, novo dispositivo ou nova ferramenta:

- [ ] A nova capacidade é realmente necessária?
- [ ] Ela pode funcionar localmente?
- [ ] Quais dados sairão de casa?
- [ ] Quais entidades ficarão visíveis para a IA?
- [ ] Quais ações poderão ser executadas?
- [ ] Alguma ação é física, financeira ou irreversível?
- [ ] É necessária confirmação separada?
- [ ] Existe registro de auditoria da ação?
- [ ] Como revogar o acesso se algo der errado?
- [ ] O README e este documento continuam verdadeiros depois da mudança?

## Se algo der errado

1. Desconectar ou desativar a integração afetada.
2. Revogar chaves e tokens que possam ter vazado.
3. Trocar senhas relacionadas e revisar sessões ativas.
4. Verificar registros do Home Assistant e do provedor de nuvem.
5. Só reativar depois de entender a causa e reduzir a permissão envolvida.

## Decisões atuais

- A EVA é um projeto pessoal, não um produto comercial.
- Segurança não será delegada a uma skill instalada no modelo.
- O agente conversacional não terá acesso livre ao computador ou à casa.
- Novas capacidades entram uma por vez, com revisão do risco.
- O objetivo é uma assistente útil sem transformar a casa em uma superfície de ataque.
