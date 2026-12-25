# Manage contracts in Blueclause with your AI assistant

[Blueclause](https://blueclause.com) is a [Contract Lifecycle Management (CLM) platform](https://blueclause.com/product/contract-management). Build your first register, compare a legacy export with the new records or find out what changed since last month. Ask your assistant which agreements need attention in the next 90 days and how much each renewal will cost.

This plugin bundles the [contract management skill](skills/contract-management/SKILL.md) and Blueclause MCP connection. [Create a free account](https://blueclause.com/signup) or [join your team](https://blueclause.com/docs/members#accept-an-invitation).

Working with your own files, or already connected over MCP? [Get the standalone skill](https://github.com/blueclause/skills). It works with your folders and spreadsheet without an account.

## Install in Claude Code

```text
/plugin install blueclause --marketplace blueclause/plugins
```

## Connect and verify

1. Ask “Which Blueclause workspaces can you access?” Sign in when prompted.
2. Select your workspaces. Editors start with write access. For lookups, choose **Edit permissions → Read only → Apply permissions** before **Allow access**.
3. Check that the expected workspace appears. If it’s missing, check your invited email and the workspaces you authorized. Name the workspace in your next request.

**No sign-in prompt?** In Claude Code, open `/mcp`, select Blueclause and choose **Authenticate**. See the [connection guide](https://blueclause.com/docs/connect-agent) for other Claude clients.

> In our Finance workspace, check these selected signed agreements and amendments. Which need notice next month? Cite each clause. Flag missing dates, late reminders and gaps in access.

## Work in Blueclause

The skill prepares changes for review. Choose the exact files and versions to use, then apply approved changes in Blueclause.

| Module | Ask your assistant | Finish in Blueclause |
| --- | --- | --- |
| [Contracts](https://blueclause.com/docs/contracts) | Match an order to its master agreement, flag duplicates and check extracted terms against the signed copies. | [Import](https://blueclause.com/docs/import) the missing agreements and confirm uncertain terms. |
| [Reviews](https://blueclause.com/docs/reviews-mcp) | Compare two selected drafts. Show what changed, which requests remain open and any unrelated edits. | Review each decision and the exact reply before locking it. Keep internal fallbacks private. [Add the next revision](https://blueclause.com/docs/review-versions) to the same review. |
| [Signatures](https://blueclause.com/docs/signatures) | Check the signing copy against the approved version. Map each field to a signer and flag changes. | Confirm the files, recipients and signing order before sending. [Track completion](https://blueclause.com/docs/track-signatures) and check the executed copy. |
| [Reminders](https://blueclause.com/docs/reminders) | Work back from notice deadlines and compare the proposed schedule with saved reminders. | Check recipients, time zones and channels. Verify that each intended reminder is active once. |

## Data and access

Your assistant sends tool arguments to `https://blueclause.com/api/mcp`. Results can include full contracts, files and member details. Write access can change records, share files or email signers. [Review or revoke access](https://blueclause.com/docs/connect-agent#change-access) in **Settings → MCP**.

[Privacy](https://blueclause.com/privacy) · [Terms](https://blueclause.com/terms) · [Support](https://blueclause.com/imprint)

## License

The plugin and skill are [MIT licensed](LICENSE). Blueclause reserves its name, logo and artwork.
