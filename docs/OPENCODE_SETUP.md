# OpenCode and OmniRoute

Everything is installed inside this folder. Your global `~/.config/opencode` was not changed.

| Piece | Version | Location |
|---|---|---|
| OpenCode 2 | 2.6.7 (`@opencode/cli`) | `tools/agent/` |
| OmniRoute | 3.8.56 (repo: cheaper-inference/OmniRoute) | `tools/agent/` |
| Project config | `opencode.jsonc`, `.opencode/` | repo root |
| State, database, keys | gitignored | `.local/` |

Why OpenCode 2: it is the current release. ECC's plugin targets OpenCode 1 and does not run on 2; see `ECC_SETUP.md`.
OmniRoute is installed with `--ignore-scripts`, as its README recommends.

## First-time model setup (needs your OpenRouter key)
```bash
./scripts/gateway.sh start
read -s OPENROUTER_API_KEY && export OPENROUTER_API_KEY     # paste the key; it is not echoed or saved in history
python3 -I scripts/setup-gateway.py                          # adds the provider, combos and a client key
unset OPENROUTER_API_KEY
./scripts/opencode.sh
```
Then run the acceptance test in `AI_MODEL_STRATEGY.md`. Check `./scripts/gateway.sh cli --help` if the `chat` command differs.

## Start and stop
```bash
./scripts/gateway.sh start | status | stop
./scripts/opencode.sh                  # interactive
./scripts/opencode.sh service stop     # OpenCode 2 keeps a background server
```
Dashboard: http://127.0.0.1:20128. The password is `INITIAL_PASSWORD` in `.local/omniroute/secrets.env`.

Always start OpenCode with the script. A bare `opencode` would use global settings. Do not use `--auto` here.

## What the launcher isolates
`XDG_*` point into `.local/xdg`, and `OPENCODE_DISABLE_CLAUDE_CODE=1` keeps Claude Code's global rules and skills
out. OmniRoute runs with `HOME=.local/home`. One exception: OpenCode writes temporary files to the system temp folder.

## Verification record (2026-12-27)
| Check | Result |
|---|---|
| Gateway health, localhost-only bind, 401 without key | passed |
| Priority fallback when first target returns 503 | passed, **with a mock upstream** |
| OpenCode → gateway → tool call → file written | passed, **with a mock upstream** |
| Project config, 9 agents, 9 ECC commands, 14 skills, 3 models, 4 MCP entries load | passed |
| Real Qwen/DeepSeek requests, real tool calling | **not tested: no API key** |
| `scripts/setup-gateway.py` against a real key | **not run** |

To repeat the mock test, run `node scripts/mock-upstream.mjs`, add it as a custom OpenAI-compatible provider in the
dashboard at `http://127.0.0.1:39001/v1`, and create a combo of `coder-broken` then `coder-ok`.

## Changing things
Models: edit `scripts/setup-gateway.py` (delete the old combo in the dashboard first) and `opencode.jsonc`.
Upgrades: change the pinned version in `tools/agent`, read advisories, reinstall, repeat the checks above.
Remove everything: delete `tools/agent/node_modules` and `.local/`.
