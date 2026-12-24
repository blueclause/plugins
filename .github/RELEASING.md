# Release Blueclause

The [skills repository](https://github.com/blueclause/skills) owns the instructions. Make changes there first. Keep setup details in the [connection guide](https://blueclause.com/docs/connect-agent) and tool behavior in the server descriptions.

## Update the skill

The bundled [contract-management skill](https://github.com/blueclause/skills/blob/7e8c5d1c584eb6f225b0a90156d293f20701912d/skills/contract-management/SKILL.md) comes from `blueclause/skills` v1.2.1. Copy the reviewed file unchanged. Check that its `metadata.version` equals the source tag without the leading `v`. Update the source link, tag and commit together. Verify the bundled file from the repository root.

```sh
git fetch https://github.com/blueclause/skills.git refs/tags/v1.2.1
test "$(git rev-parse 'FETCH_HEAD^{commit}')" = 7e8c5d1c584eb6f225b0a90156d293f20701912d &&
  git show FETCH_HEAD:skills/contract-management/SKILL.md | cmp - skills/contract-management/SKILL.md
```

## Check a release

1. Version the plugin independently. Keep the same plugin name, version and server URL across providers. Preserve the skill version when only packaging changes. Use the root Agent Plugins manifests for portable clients. Claude Code and Grok Terminal read `.mcp.json`. Antigravity reads its own manifest and `mcp_config.json`. Gemini CLI uses `httpUrl`.
2. Run `claude plugin validate --strict --profile directory .`, `grok plugin validate .` and `agy plugin validate --json .`. Antigravity ignores the two portable manifests when its native manifest is present.
3. Install into clean profiles. Expect one enabled `contract-management` skill and one `blueclause` server. Check OAuth with a test workspace and read-only access. A missing grant must be reported as a coverage gap.
4. Tag the reviewed commit. Repeat the [install instructions](../README.md#install) from GitHub. Keep reviewer credentials and submission archives outside this repository.
