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

> In our Finance workspace, check these selected signed agreements and amendments. Which need notice next month? Cite each clause. Flag missing dates, late reminders and gaps in access.

## Work in Blueclause

Use the MCP connection for workspace lookups. For a document review, give the skill the exact copies or a fixed export. It prepares proposals for you to apply in Blueclause.

| Module | Ask your assistant | Finish in Blueclause |
| --- | --- | --- |
| [Contracts](https://blueclause.com/docs/contracts) | Match an order to its master agreement, flag duplicates and check extracted terms against the signed copies. | [Import](https://blueclause.com/docs/import) the missing agreements and confirm uncertain terms. |
| [Reviews](https://blueclause.com/docs/reviews-mcp) | Compare two clean versions against my change list. Show what changed, which requests remain open and any unrelated edits. | Review each decision and the exact reply before locking it. Keep internal fallbacks private. [Add the next revision](https://blueclause.com/docs/review-versions) to the same review. |
| [Signatures](https://blueclause.com/docs/signatures) | Check the signing copy against the approved version. Map each field to a signer and flag changes. | Confirm the files, recipients and signing order before sending. [Track completion](https://blueclause.com/docs/track-signatures) and check the executed copy. |
| [Reminders](https://blueclause.com/docs/reminders) | Work back from notice deadlines and compare the proposed schedule with saved reminders. | Check recipients, time zones and channels. Verify that each intended reminder is active once. |

## Data and access

Your assistant sends tool arguments to `https://blueclause.com/api/mcp`. Results can include full contracts, files and member details. Write access can change records, share files or email signers. [Review or revoke access](https://blueclause.com/docs/connect-agent#change-access) in **Settings → MCP**.

[Privacy](https://blueclause.com/privacy) · [Terms](https://blueclause.com/terms) · [Support](https://blueclause.com/imprint)

## License

The plugin and skill are [MIT licensed](LICENSE). Blueclause reserves its name, logo and artwork.
