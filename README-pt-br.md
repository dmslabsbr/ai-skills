# AI Skills

[English](README.md) · **Português (Brasil)**

Três skills independentes para o Codex. Compare orçamentos de pneus recebidos pelo WhatsApp, consulte preços em lojas brasileiras ou organize suas conversas. As instruções das skills e os relatórios HTML estão em português do Brasil.

> [!IMPORTANT]
> **Antes de usar** — Na maioria dos casos, deixe o navegador aberto e faça login nas páginas necessárias no perfil que o Codex pode controlar. Para consultar conversas ou orçamentos de pneus, deixe o WhatsApp Web conectado no Chrome à conta desejada. Muitas lojas permitem consultar preços sem login, mas algumas exigem que você entre na conta para calcular o frete ou ver descontos.

## Como instalar uma skill

Escolha uma das opções abaixo. Copie a **linha de instalação para o chat do Codex** e envie. Quando a instalação terminar, experimente o exemplo de uso em uma nova mensagem. Se a skill não aparecer, reinicie o Codex. Cada pasta contém os arquivos da respectiva skill. Você pode instalar só a que quiser.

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

## Instalação manual

Baixe o repositório em **Code → Download ZIP**, descompacte o arquivo e copie apenas a pasta desejada de `skills/` para `~/.agents/skills/` na sua pasta de usuário. Mantenha todas as subpastas. Para o WhatsApp, por exemplo, o caminho final será `~/.agents/skills/whatsapp-web/SKILL.md`. Use um único método de instalação por skill para evitar duplicatas.

[Guia de skills do Codex](https://learn.chatgpt.com/docs/build-skills) · [Relatar um problema](https://github.com/dmslabsbr/ai-skills/issues) (omita dados privados)
