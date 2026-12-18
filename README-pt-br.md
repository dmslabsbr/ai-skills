# AI Skills

[English](README.md) · **Português (Brasil)**

Três skills independentes para o Codex. Compare orçamentos de pneus recebidos pelo WhatsApp, consulte preços em lojas brasileiras ou organize suas conversas. As instruções das skills e os relatórios HTML estão em português do Brasil.

> [!IMPORTANT]
> **Antes de usar** — Na maioria dos casos, deixe o navegador aberto e faça login nas páginas necessárias no perfil que o Codex pode controlar. Para consultar conversas ou orçamentos de pneus, deixe o WhatsApp Web conectado no Chrome à conta desejada. Muitas lojas permitem consultar preços sem login, mas algumas exigem que você entre na conta para calcular o frete ou ver descontos.

## Como instalar uma skill no Codex

O `$skill-installer` **já vem instalado no Codex** e baixa a skill escolhida diretamente do GitHub. Para executar o comando, copie a linha inteira abaixo da skill desejada e envie **no chat do Codex**. Não é preciso abrir o terminal. Teste o exemplo em uma nova mensagem. Se a skill não aparecer, reinicie o Codex.

Se usa outro aplicativo, veja [Kiro, Antigravity e Claude](#kiro-antigravity-e-claude).

### 1. Pesquisa de pneus pelo WhatsApp

[Consultar instruções](skills/pesquisa-pneus-whatsapp/SKILL.md) · `pesquisa-pneus-whatsapp`

```text
$skill-installer install https://github.com/dmslabsbr/ai-skills/tree/main/skills/pesquisa-pneus-whatsapp
```

> Use $pesquisa-pneus-whatsapp para comparar os orçamentos de dois pneus novos recebidos nos últimos cinco dias no WhatsApp Business. Inclua montagem, alinhamento e balanceamento. Mostre o desamasso de rodas à parte.

A skill pergunta pelas especificações que faltarem antes de abrir as conversas. Confere atualizações de estoque, fotos das etiquetas e áudios acessíveis, além de indicar totais incompletos. Por padrão, consulta as propostas já recebidas. O envio de mensagens exige autorização explícita e destinatário definido. A instalação da skill geral de WhatsApp é opcional.

### 2. Pesquisa de preços em lojas brasileiras

[Consultar instruções](skills/pesquisa-precos-produtos/SKILL.md) · `pesquisa-precos-produtos`

```text
$skill-installer install https://github.com/dmslabsbr/ai-skills/tree/main/skills/pesquisa-precos-produtos
```

> Use $pesquisa-precos-produtos para comparar preços de um SSD Samsung 990 PRO de 2 TB novo, sem dissipador, no Brasil. Mostre os valores no Pix e parcelados, com frete.

Escolha o navegador e informe o CEP de entrega para estimar frete e prazo. Se preferir, prossiga sem CEP e deixe o frete em aberto. A skill compara vendedores, versões, impostos e prazos em uma tabela no chat e em um relatório HTML para baixar. A consulta não efetua compras.

### 3. WhatsApp Web

[Consultar instruções](skills/whatsapp-web/SKILL.md) · `whatsapp-web`

```text
$skill-installer install https://github.com/dmslabsbr/ai-skills/tree/main/skills/whatsapp-web
```

> Use $whatsapp-web para listar minhas conversas, inclusive as arquivadas, com a quantidade de mensagens não lidas e as etiquetas visíveis. Mantenha as conversas fechadas e gere uma tabela HTML com filtros.

Você também pode pedir um resumo ou uma limpeza. As instruções exigem confirmação antes de limpar o histórico ou apagar mensagens de texto ou fotos selecionadas. As mensagens favoritas são preservadas. **A exclusão pode ser irreversível.** Confira a conta, a conversa e a seleção antes de confirmar.

## O que você precisa

- **Acesso ao navegador.** Use o Codex com controle do navegador. Para consultar o WhatsApp ao vivo, conecte sua conta pessoal ou Business ao [WhatsApp Web](https://web.whatsapp.com/) em um perfil do Chrome que o Codex possa controlar. Instalar uma skill não concede acesso à conta.
- **Relatórios e mídias.** Os geradores de HTML incluídos usam Python 3 e sua biblioteca padrão. Para analisar áudios, é preciso ter acesso à reprodução ou à transcrição local. As skills não incluem um modelo de transcrição.
- **Privacidade.** Abrir uma conversa pode marcar mensagens como lidas. O WhatsApp pode sincronizar apenas parte do histórico. Mantenha relatórios e mídias baixadas em local privado. Os exemplos usam controles em português, que podem variar conforme o idioma e a versão da interface.

## Kiro, Antigravity e Claude

Os comandos com `$skill-installer` são exclusivos do Codex. No Kiro, use apenas o endereço do GitHub da linha de instalação. Para os demais aplicativos, baixe **Code → Download ZIP**, extraia o arquivo e escolha uma pasta dentro de `skills/`. Mantenha o `SKILL.md` e todas as subpastas juntos. O símbolo `~` representa sua pasta de usuário.

- **[Kiro IDE](https://kiro.dev/docs/skills/)** — Abra **Agent Steering & Skills → + → Import a skill**. Escolha a importação por URL e cole o endereço completo da pasta da skill, incluindo o trecho `/tree/main/skills/...`. Também é possível importar a pasta local extraída.
- **[Google Antigravity IDE](https://antigravity.google/docs/skills/)** — Copie a pasta escolhida para `.agents/skills/` na raiz do projeto ou para `~/.gemini/config/skills/` em todos os projetos. Confira em **Customizations** no painel do agente.
- **[Claude Code](https://code.claude.com/docs/en/skills)** — Copie a pasta para `.claude/skills/` no projeto ou `~/.claude/skills/` para uso pessoal. Por exemplo, se o arquivo estiver em `~/.claude/skills/whatsapp-web/SKILL.md`, digite `/whatsapp-web` no chat.
- **[Claude na web](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — Com a execução de código e a criação de arquivos habilitadas, crie um novo ZIP contendo apenas a pasta da skill escolhida. Em [Plugins](https://claude.ai/plugins), selecione **Add → Upload plugin** e envie esse ZIP. Se aparecer o menu antigo, use **Customize → Skills → + → Create skill → Upload a skill**.

**Limites de uso.** Estas skills foram desenvolvidas para o Codex. Outros agentes podem precisar de adaptações para controlar o Chrome, analisar mídia ou executar scripts locais. Se o agente não puder acessar sua sessão do WhatsApp, forneça trechos ou exportações sem dados sensíveis para análise.

## Instalação manual no Codex

Baixe o repositório em **Code → Download ZIP**, descompacte o arquivo e copie apenas a pasta desejada de `skills/` para `~/.agents/skills/` na sua pasta de usuário. Mantenha todas as subpastas. Para o WhatsApp, por exemplo, o caminho final será `~/.agents/skills/whatsapp-web/SKILL.md`. Use um único método de instalação por skill para evitar duplicatas.

[Guia de skills do Codex](https://learn.chatgpt.com/docs/build-skills) · [Relatar um problema](https://github.com/dmslabsbr/ai-skills/issues) (omita dados privados)
