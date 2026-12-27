@AGENTS.md

## Claude Code's role in this repository
Planning, research, architecture, documentation, environment setup, security review and code review. OpenCode is the
primary implementer. Do not implement application features unless the user asks.

- Before editing, check `git status`. If OpenCode has uncommitted work, stop and ask.
- Review OpenCode's branch with `git diff main...<branch>` and report findings instead of rewriting them.
- Keep all tooling and config inside this folder. Never change global Claude Code or OpenCode configuration.
- Verify versions, licences and APIs against current official sources before recommending them.
- Default model: Claude Sonnet. Use Opus only for hard architecture or security questions.
