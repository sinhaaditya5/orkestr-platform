# System architecture

```mermaid
flowchart LR
  B[Browser] --> W[Next.js on Vercel]
  W --> S[(Supabase: Postgres + Auth + Storage, RLS)]
  B -- signed upload / download --> S
  W --> L[Hosted LLM API]
  W -- jobs, Phase 3 --> G[GPU adapter on cloud GPU]
  G -- result files --> S
```

Developer tooling is separate and local: `OpenCode → OmniRoute (127.0.0.1:20128) → OpenRouter → open-weight models`.

## Modules inside `apps/web/src` (created as features arrive)
```
app/                 routes: (marketing), (client), (freelancer), api/
features/<module>/   planner, talent, coordinator, workspace, quality, commercial
lib/ai/              gateway, schemas, prompts, fallbacks
lib/db/              Supabase clients and generated types
components/ui/       shadcn
components/three/    scenes (client only)
```
A feature may import `lib/`, never another feature's internals. All of them share the `projects` row.

## Request flow for AI planning
Action authenticates → checks usage limit → calls `lib/ai` → validates with Zod (one repair attempt, then fallback
model, then template) → stores a **draft** `project_plans` version and an `ai_runs` row → client approves → tasks
and milestones are created in one database transaction.

## GPU jobs (Phase 3)
`POST /api/jobs` inserts `queued` → calls the adapter with signed input and output URLs → status moves only
`queued → running → succeeded | failed | cancelled` → UI polls. Adapter requests and callbacks are authenticated.

## Failure behaviour
| Failure | Behaviour |
|---|---|
| Model API down or out of credit | Labelled deterministic template; manual editing still works |
| GPU endpoint cold or down | Job fails with a retry button; nothing else is affected |
| Supabase paused (free tier) | App shows an error page; restore from the dashboard |
