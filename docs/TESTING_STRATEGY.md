# Testing strategy

| Level | Tool | Covers | Where |
|---|---|---|---|
| Static | TypeScript, ESLint | all code | `pnpm typecheck`, `pnpm lint` |
| Unit | Vitest | schemas, scoring, state machines, budget maths | `apps/web/src/**/*.test.ts` |
| Integration | Vitest + a Supabase test project | RLS, actions, routes | from Phase 1 |
| End to end | Playwright | user journeys | `tests/e2e/` |

Rules
- Every table gets a two-user isolation test.
- Model and GPU calls are mocked in tests. Real-model evaluations are manual and recorded.
- A bug fix starts with a failing test.
- Never point tests at production data.

Now: one unit test and one browser smoke test (home page and 3D canvas), both passing. CI runs `pnpm verify`
(not e2e yet; add it in Phase 1). The CI workflow has not run: there is no GitHub remote.
Vitest runs in Node; add `happy-dom` and Testing Library only when component tests are needed.
