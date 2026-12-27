# ECC integration

Source: https://github.com/affaan-m/ECC, v2.2.3 (commit `c05b2d6`), MIT. Licence in `.opencode/licenses/`.

## Method
ECC's OpenCode installer target writes only to `~/.config/opencode`, so it was **not** run. ECC's OpenCode README also
documents copying commands, prompts and instructions into a project; that is what `scripts/vendor-agent-assets.py`
does. ECC is installed once, in OpenCode only. Claude Code has no ECC install.

## Included
- Commands: `/plan /tdd /code-review /security /build-fix /e2e /verify /test-coverage /refactor-clean`
- Agents: planner, architect, code-reviewer, security-reviewer, tdd-guide, build-error-resolver, e2e-runner,
  database-reviewer, refactor-cleaner (the read-only ones are denied edits)
- Skills (loaded on demand): TDD, security review, coding standards, frontend, backend, e2e, verification, API design,
  migrations, Postgres, React patterns, React testing

## Not included
- **Hooks and custom tools.** They use the OpenCode 1 plugin API, which OpenCode 2 cannot run. The plugin also
  auto-approves formatter and test commands. `pnpm verify` and CI cover verification instead.
- Other-language agents and the rest of the catalogue: unnecessary context.

## Caveats
Loading is verified (commands, agents and skills appear in OpenCode). No command has been run with a real model.
Some ECC text assumes Claude Code or OpenCode 1; `AGENTS.md` wins on conflict.

## Update
Change the pinned commit in the script, run `python3 -I scripts/vendor-agent-assets.py`, review `git diff`.
