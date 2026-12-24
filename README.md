[![Blueclause agent plugins — checking signature status](https://raw.githubusercontent.com/blueclause/plugins/main/.github/header.jpg)](https://blueclause.com)

<p align="center">
  <a href="https://blueclause.com"><strong>Blueclause</strong></a> &nbsp;·&nbsp;
  <a href="https://blueclause.com/signup">Sign up free</a> &nbsp;·&nbsp;
  <a href="https://blueclause.com/docs">Docs</a>
</p>

# Manage contracts in Blueclause with your AI assistant

[Blueclause](https://blueclause.com) is a [Contract Lifecycle Management (CLM) platform](https://blueclause.com/product/contract-management). Build your first register, compare a legacy export with the new records or find out what changed since last month. Ask your assistant which agreements need attention in the next 90 days and how much each renewal will cost.

This plugin bundles the [contract management skill](skills/contract-management/SKILL.md) and Blueclause MCP connection. [Create a free account](https://blueclause.com/signup) or [join your team](https://blueclause.com/docs/members#accept-an-invitation).

Working with your own files, or already connected over MCP? [Get the standalone skill](https://github.com/blueclause/skills). It works with your folders and spreadsheet without an account.

## Install

Choose one method for your assistant. Start a new session after installing.

### Claude Code

```sh
claude plugin marketplace add blueclause/plugins
claude plugin install blueclause@blueclause
```

### Codex

```sh
codex plugin marketplace add blueclause/plugins
codex plugin add blueclause@blueclause
```

### GitHub Copilot CLI

```sh
copilot plugin marketplace add blueclause/plugins
copilot plugin install blueclause@blueclause
```

### Other clients

- **VS Code** — Run **Chat: Install Plugin from Source** and paste `https://github.com/blueclause/plugins`.
- **Cursor or Grok Build Agents Window** — For a [local install](https://docs.grok.com/build/agents-window/plugins), clone this repository into `~/.cursor/plugins/local/blueclause` and reload the window. Your organization must allow local plugins.
- **Grok Terminal** — Run `grok plugin install https://github.com/blueclause/plugins`. Run `grok inspect --json` to check the skill and the plugin’s MCP server.
- **Antigravity CLI** — Run `agy plugin install https://github.com/blueclause/plugins`.
- **Gemini CLI (legacy)** — Run `gemini extensions install https://github.com/blueclause/plugins`.

## Connect and verify

1. Ask “Which Blueclause workspaces can you access?” Sign in when prompted.
2. Select your workspaces. Editors start with write access. For lookups, choose **Edit permissions → Read only → Apply permissions** before **Allow access**.
3. Check that the expected workspace appears. If it’s missing, check your invited email and the workspaces you authorized. Name the workspace in your next request.

**No sign-in prompt?** Authenticate the existing connection in your client.

- **Claude Code** — Open `/mcp`, select Blueclause and choose **Authenticate**.
- **Codex CLI** — Run `codex mcp login blueclause`.
- **GitHub Copilot CLI** — Run `/mcp auth blueclause` in a session.
- **Cursor** — Open **Customize**, search for `blueclause` and choose **Authenticate** under **MCPs**.
- **Antigravity** — Open `/plugin` → **Installed → Blueclause → Sign in**.
- **Gemini CLI** — Run `/mcp auth blueclause`.

> In our Finance workspace, which agreements need notice next month? Cite each clause. Flag agreements with missing dates, late reminders or gaps in access. Leave the records unchanged.

## Data and access

Your assistant sends tool arguments to `https://blueclause.com/api/mcp`. Results can include full contracts, files and member details. Write access can change records, share files or email signers. [Review or revoke access](https://blueclause.com/docs/connect-agent#change-access) in **Settings → MCP**.

[Privacy](https://blueclause.com/privacy) · [Terms](https://blueclause.com/terms) · [Support](https://blueclause.com/imprint)

## License

The plugin and skill are [MIT licensed](LICENSE). Blueclause reserves its name, logo and artwork.
