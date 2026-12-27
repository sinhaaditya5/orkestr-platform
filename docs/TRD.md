# Technical requirements and stack

## Stack (verified 2026-12-27; the lockfile is the source of truth)
| Area | Choice |
|---|---|
| Runtime | Node 24, pnpm 11 workspace |
| Web | Next.js 16.5.3 App Router (Cache Components on), React 19.3.1, TypeScript 5 |
| UI | Tailwind 4.3, shadcn/ui (radix-nova), lucide |
| 3D | three 0.188, @react-three/fiber 9.8, @react-three/drei 10.7 |
| Data | Supabase: Postgres, Auth, Storage, RLS |
| AI | AI SDK 7, `@ai-sdk/openai-compatible`, Zod 4 |
| Tests | Vitest 5, Playwright 1.66, ESLint 9 |
| Hosting | Vercel, Supabase, cloud GPU (Phase 3) |

Pins that matter: React stays below 19.4 (`@react-three/fiber` peer range). ESLint stays on 9 (Next's lint plugins
do not accept 10). TypeScript stays below 6.1 (`eslint-config-next` peer range).

## Decisions
| Decision | Reason |
|---|---|
| Small monorepo: one app, no packages yet | Keeps a place for Phase 3 services without inventing boundaries now |
| Server Actions for UI mutations; Route Handlers for AI, uploads, jobs, webhooks | Actions for forms; HTTP where other clients or long jobs need it |
| No ORM; `supabase-js` with generated types | RLS applies to the user's session; SQL migrations are the schema |
| Hosted Supabase for development | Local Supabase needs Docker, which is not installed |
| Product AI calls a hosted API, never the laptop gateway | OmniRoute is developer tooling |
| GPU work behind an HTTP job adapter | Keeps CUDA out of the web app |
| No queue service in MVP | A `jobs` table plus polling is enough for one developer |

## Non-functional requirements
- Authorisation on every read and write; RLS on every table.
- Pages usable at 360 px width; WCAG 2.2 AA for core flows.
- LCP under 2.5 s on the landing page; 3D lazy-loaded and never blocking.
- AI calls have timeouts, a fallback and per-user limits.
- The app still works with `AI_DISABLED=true`.
