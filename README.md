# AI Skills

**English** · [Português (Brasil)](README-pt-br.md)

Three independent skills for Codex. Compare tire quotes from WhatsApp, check online prices in Brazil or organize your chats. The skill instructions and HTML reports are in Brazilian Portuguese.

> [!IMPORTANT]
> **Before you start** — In most cases, keep your browser open and sign in to the sites you need using the browser profile Codex can control. To review chats or tire quotes, keep WhatsApp Web signed in to the right account in Chrome. Many stores show public prices, but some require you to sign in to check shipping costs or see discounts.

## Install a skill in Codex

Codex **comes with `$skill-installer` preinstalled**. It downloads the selected skill directly from GitHub. To run the command, copy the entire line under the skill you want and send it **in the Codex chat**. No terminal is needed. Try the example in a new message. If the skill does not appear, restart Codex.

Using another app? See [Kiro, Antigravity and Claude](#kiro-antigravity-and-claude).

### 1. Tire quotes from WhatsApp

[Review the instructions](skills/pesquisa-pneus-whatsapp/SKILL.md) · `pesquisa-pneus-whatsapp`

```text
$skill-installer install https://github.com/dmslabsbr/ai-skills/tree/main/skills/pesquisa-pneus-whatsapp
```

> Use $pesquisa-pneus-whatsapp to compare quotes for two new tires from the last five days in WhatsApp Business. Include mounting, alignment and balancing. Show wheel straightening separately.

The skill asks for missing specifications before opening chats. It checks stock updates, label photos and accessible voice notes, and flags incomplete totals. It uses existing quotes by default. Contacting a shop requires explicit permission and a named recipient. The general WhatsApp skill is optional.

### 2. Online prices in Brazil

[Review the instructions](skills/pesquisa-precos-produtos/SKILL.md) · `pesquisa-precos-produtos`

```text
$skill-installer install https://github.com/dmslabsbr/ai-skills/tree/main/skills/pesquisa-precos-produtos
```

> Use $pesquisa-precos-produtos to compare one new Samsung 990 PRO 2 TB SSD without a heatsink in Brazil. Show Pix and installment prices, including shipping.

Choose a browser and provide a Brazilian postal code (CEP) for delivery estimates, or skip the code to leave shipping open. The skill compares sellers, variants, taxes and delivery dates in a chat table and a downloadable HTML report. It does not place orders.

### 3. WhatsApp Web

[Review the instructions](skills/whatsapp-web/SKILL.md) · `whatsapp-web`

```text
$skill-installer install https://github.com/dmslabsbr/ai-skills/tree/main/skills/whatsapp-web
```

> Use $whatsapp-web to list my chats, including archived ones, with unread counts and visible labels. Keep chats closed and create a filterable HTML table.

You can also summarize a chat or request a cleanup. The instructions require confirmation before clearing history or deleting selected text messages or photos. They preserve starred messages. **Deletion may be irreversible.** Check the account, chat and selection before confirming.

## What you need

- **Browser access.** Use Codex with browser controls. For live WhatsApp tasks, sign in to [WhatsApp Web](https://web.whatsapp.com/) in a Chrome profile that Codex can control. Personal and Business accounts are supported. Installing a skill grants no account access.
- **Reports and media.** The included HTML generators use Python 3 and its standard library. Audio review requires playback or local transcription support. The skills do not bundle a speech model.
- **Privacy.** Opening a chat may mark messages as read. WhatsApp may only sync part of the history. Keep reports and downloaded media private. The browser examples use Portuguese interface labels, which may vary by language and version.

## Kiro, Antigravity and Claude

The `$skill-installer` commands are specific to Codex. For Kiro, use just the GitHub URL from the installation line. For the other apps, select **Code → Download ZIP**, extract the archive and choose one folder inside `skills/`. Keep `SKILL.md` and all subfolders together. The symbol `~` stands for your home directory.

- **[Kiro IDE](https://kiro.dev/docs/skills/)** — Open **Agent Steering & Skills → + → Import a skill**. Choose the repository URL option and paste the full skill folder URL, including `/tree/main/skills/...`. You can also import the extracted local folder.
- **[Google Antigravity IDE](https://antigravity.google/docs/skills/)** — Copy the selected folder into `.agents/skills/` at the project root or into `~/.gemini/config/skills/` for all projects. Check **Customizations** in the agent panel.
- **[Claude Code](https://code.claude.com/docs/en/skills)** — Copy the folder into `.claude/skills/` in your project or `~/.claude/skills/` for personal use. For example, if the file is at `~/.claude/skills/whatsapp-web/SKILL.md`, type `/whatsapp-web` in chat.
- **[Claude on the web](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — With code execution and file creation enabled, create a new ZIP containing only the chosen skill folder. Open [Plugins](https://claude.ai/plugins), select **Add → Upload plugin** and upload that ZIP. If you see the older menu, use **Customize → Skills → + → Create skill → Upload a skill**.

**Compatibility.** These skills were developed for Codex. Other agents may need adjustments to control Chrome, process media or run local scripts. If your agent cannot access your WhatsApp session, you can provide redacted excerpts or exports for analysis.

## Manual installation in Codex

Download the repository with **Code → Download ZIP**, extract it and copy just the desired folder from `skills/` into `~/.agents/skills/` in your home directory. Keep all subfolders. For example, you should end up with `~/.agents/skills/whatsapp-web/SKILL.md`. Use one installation method per skill to avoid duplicate entries.

[Codex skills guide](https://learn.chatgpt.com/docs/build-skills) · [Report an issue](https://github.com/dmslabsbr/ai-skills/issues) (omit private data)
