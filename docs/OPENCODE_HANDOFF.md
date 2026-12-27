# OpenCode handoff

## Product
ORKESTR: a client describes an outcome; AI makes a structured project, recommends people, tracks delivery and helps
check quality. Humans do the work. See `PRD.md`.

## Decisions
Next.js 16 App Router, React 19.3, Tailwind 4, shadcn/ui, R3F, Supabase with RLS, AI SDK + Zod with deterministic
fallbacks. One app in a small pnpm workspace. Payments simulated. GPU work only behind cloud adapters. See `TRD.md`.

## Layout
`apps/web` (app) · `supabase/` · `tests/e2e/` · `docs/` · `scripts/` and `tools/agent/` (tooling) · `packages/`, `services/`, `infra/` (empty)

## Coding rules
`AGENTS.md`. Next.js 16 differs from older versions: read `node_modules/next/dist/docs/` via `apps/web/AGENTS.md`.

## Models
`omniroute/orkestr-code` (Qwen3-Coder-Next with fallback), `orkestr-secondary`, `orkestr-fallback`. See `AI_MODEL_STRATEGY.md`.

## Testing
`pnpm verify` · `pnpm test:e2e`

## Protocol between Claude Code and OpenCode
1. One writer at a time. The "Baton" line below says who.
2. Start: `git status` must be clean; branch from `main`.
3. Finish: `pnpm verify`, commit, update Status below, set Baton to `review`.
4. Claude Code reviews the diff and reports; OpenCode fixes. The user merges.

## Status
- **Baton:** OpenCode, after the user completes the two prerequisites below.
- **Done:** environment, docs, scaffold, placeholder home page, 3D smoke scene.
- **Not done:** every product feature, database schema, auth.
- **Prerequisites:** (1) model setup in `OPENCODE_SETUP.md` and its acceptance test; (2) a Supabase dev project with keys in `apps/web/.env.local`.
- **Phase order:** 1 Foundation → 2 AI execution → 3 3D → 4 Commercial (`DEVELOPMENT_PLAN.md` has the task order).

## First task
> Branch `feat/p1-schema`. Write the first migration for the Phase 1 tables in `docs/DATABASE.md`: constraints,
> indexes on foreign keys, RLS enabled with policies, and `private.is_project_member`. Add seed skills. Add an
> integration test proving that one client cannot read or change another client's project, and that a user cannot
> change their own `role`. Run `/plan` first and wait for approval. Do not build UI in this task. Show me the SQL
> before running `supabase db push`.

Then: Supabase auth with email sign-in (`feat/p1-auth`).
