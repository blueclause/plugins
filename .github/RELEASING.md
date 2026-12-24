# Release Blueclause

The [skills repository](https://github.com/blueclause/skills) owns the instructions. Make changes there first. Keep setup details in the [connection guide](https://blueclause.com/docs/connect-agent) and tool behavior in the server descriptions.

## Update the skill

The bundled [contract-management skill](https://github.com/blueclause/skills/blob/599b958a844cbbd27997365d4aac48463120a155/skills/contract-management/SKILL.md) comes from `blueclause/skills` v1.1.0. Copy the reviewed file unchanged and update this link and version together. Verify the bundled file against the pinned source from the repository root.

```sh
git fetch https://github.com/blueclause/skills.git refs/tags/v1.1.0
test "$(git rev-parse 'FETCH_HEAD^{commit}')" = 599b958a844cbbd27997365d4aac48463120a155 &&
  git diff --exit-code FETCH_HEAD -- skills/contract-management/SKILL.md
```

## Check a release

1. Keep the same name, version and server URL across providers. Use the root Agent Plugins manifests for portable clients. Claude Code and Grok Terminal read `.mcp.json`. Antigravity reads its own manifest and `mcp_config.json`. Gemini CLI uses `httpUrl`.
2. Run `claude plugin validate --strict --profile directory .`, `grok plugin validate .` and `agy plugin validate --json .`. Antigravity ignores the two portable manifests when its native manifest is present.
3. Install into clean profiles. Expect one enabled `contract-management` skill and one `blueclause` server. Check OAuth with a test workspace and read-only access. A missing grant must be reported as a coverage gap.
4. Tag the reviewed commit. Repeat the [install instructions](../README.md#install) from GitHub. Keep reviewer credentials and submission archives outside this repository.
