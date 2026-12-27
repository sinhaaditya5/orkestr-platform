# ORKESTR: rules for coding agents

AI-native project execution platform. AI coordinates the work; humans execute it.

## Read first
- `docs/OPENCODE_HANDOFF.md` (current state and next task)
- The doc for your area: `docs/TRD.md`, `DATABASE.md`, `API.md`, `AI_ARCHITECTURE.md`, `FRONTEND_DESIGN_SYSTEM.md`, `SECURITY.md`

## Layout
- `apps/web`: Next.js 16 App Router, the only deployable app. It has its own `AGENTS.md`: read the bundled Next docs before writing Next code.
- `packages/`: empty until a second consumer exists. `services/`: empty until Phase 3.
- `supabase/`: config, migrations, seed. `tests/e2e/`: Playwright.
- `tools/agent/`, `scripts/`: developer tooling. Not part of the app.

## Coding rules
- TypeScript strict. No `any` without a comment giving the reason.
- Server Components by default. `"use client"` only for interaction or 3D.
- Validate every external input with Zod: forms, route handlers, webhooks and all model output.
- Server Actions and Route Handlers authenticate and authorise on every call. RLS is the backstop, not the only check.
- Secrets are server-only. Only `NEXT_PUBLIC_*` reaches the browser.
- Schema changes go in a new file in `supabase/migrations/`, with RLS enabled and policies in the same file. Never edit an applied migration.
- Money is stored as integer minor units plus a currency code. Payments are simulated; never add real escrow or custody.
- Model output never writes to the database without validation, and anything affecting people or money needs user approval.
- Do not fake features. If something is not built, the UI says so or omits it.
- Tailwind + shadcn/ui only. No StyleX, CSS-in-JS or second component library.
- Ask before adding a dependency. Check licence and maintenance first.

## Commands
`pnpm dev` · `pnpm verify` (lint, typecheck, unit, build) · `pnpm test:e2e`

## Done means
`pnpm verify` passes, new behaviour has tests, affected docs are updated, and the handoff doc's status section is current.

## Git
- One agent writes at a time. See the handoff protocol in `docs/OPENCODE_HANDOFF.md`.
- Branches: `feat/<phase>-<topic>`, `fix/<topic>`. Small conventional commits. Do not push or merge unless the user asks.
- Never commit `.env*`, `.local/`, model weights or generated assets (the README images in `docs/assets/` are the exception).
- No `Co-Authored-By` trailers for AI tools and no "Generated with ..." lines in commits or PRs.
