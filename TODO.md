
# 📋 Plano de Desenvolvimento: Scraper de Alertas 99Freelas

## 🏗️ Fase 1: Ambiente e Setup
- [ ] Configurar ambiente virtual Python (`venv`).
- [ ] Instalar dependências: `selenium`, `webdriver-manager`, `requests`.
- [ ] Criar conta no Telegram e configurar um Bot via [@BotFather](https://t.me/botfather) OU Usar comunicação via Email usando protocolo SMTP.
- [ ] Obter o `TOKEN` do bot e o seu `CHAT_ID` pessoal.
- [ ] Configurar um perfil de usuário do Chrome no Selenium para persistir login (evitar Captchas constantes).

## 🔍 Fase 2: Pesquisa e Mapeamento (DOM)
- [ ] Mapear seletores HTML da página de login (email e senha).
- [ ] Mapear o seletor da lista de propostas no painel do 99Freelas.
- [ ] Identificar o elemento específico que indica "Nova Mensagem" ou "Status da Proposta".
- [ ] Testar os seletores via Console do Desenvolvedor (F12) para garantir estabilidade.

## 💻 Fase 3: Desenvolvimento do Core (Selenium)
- [ ] Implementar script de login automático.
- [ ] Implementar a navegação até a página de propostas/notificações.
- [ ] Criar lógica de raspagem dos dados (Status, Nome do Projeto, Link).
- [ ] Implementar `WebDriverWait` para lidar com carregamentos dinâmicos de forma segura.

## 🔔 Fase 4: Lógica de Monitoramento e Alerta
- [ ] Criar função `enviar_mensagem_telegram()` usando a biblioteca `requests`.
- [ ] Implementar sistema de armazenamento local (JSON ou SQLite) para salvar o último estado conhecido.
- [ ] Criar motor de comparação: `se status_atual != status_anterior: disparar_alerta()`.
- [ ] Configurar o loop de execução (ex: verificar a cada 10 ou 15 minutos).

## 🚀 Fase 5: Otimização e Refinamento
- [ ] Ativar o modo `headless` no Selenium (rodar sem interface gráfica).
- [ ] Implementar tratamento de exceções (`try/except`) para quedas de conexão ou erros de timeout.
- [ ] Adicionar logs simples para monitorar se o robô está ativo.
- [ ] (Opcional) Configurar o script para iniciar automaticamente com o sistema operacional.