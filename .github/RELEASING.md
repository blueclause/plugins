# Release Blueclause

The [skills repository](https://github.com/blueclause/skills) owns the instructions. Make changes there first. Keep setup details in the [connection guide](https://blueclause.com/docs/connect-agent) and tool behavior in the server descriptions.

## Update the skill

Pin the reviewed release tag and commit in [scripts/skill.py](../scripts/skill.py). Run `python3 scripts/skill.py --sync` and review the diff. The script downloads only the pinned public skill. Run `python3 scripts/skill.py` to check for drift. Neither command runs during installation.

## Check a release

1. Keep the same name, version and server URL across providers. Use the root Agent Plugins manifests for portable clients. Claude Code uses an inline server. Antigravity reads its own manifest and `mcp_config.json`. Gemini CLI uses `httpUrl`.
2. Run `claude plugin validate --strict --profile directory .`, `grok plugin validate .` and `agy plugin validate --json .`. Antigravity ignores the two portable manifests when its native manifest is present.
3. Install into clean profiles. Expect one enabled `contract-management` skill and one `blueclause` server. Check OAuth with a test workspace and read-only access. A missing grant must be reported as a coverage gap.
4. Tag the reviewed commit. Repeat the [install instructions](../README.md#install) from GitHub. Keep reviewer credentials and submission archives outside this repository.
