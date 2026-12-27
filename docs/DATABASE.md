# Database design

Postgres on Supabase. Design only: no migration exists yet. Each table gets `id uuid`, `created_at`, `updated_at`
unless noted, and **RLS enabled in the migration that creates it**.

## Tables by phase
**Phase 1**
- `profiles` (id = auth.users.id, role `client|freelancer|admin`, display_name)
- `freelancer_profiles` (headline, bio, rate_minor, currency, weekly_hours, available_from, published)
- `skills`, `freelancer_skills`, `portfolio_items`
- `projects` (client_id, title, brief, status `draft|planning|open|in_progress|in_review|completed|cancelled`)
- `project_members` (project_id, user_id, role `owner|freelancer`, status `invited|active|removed`)

**Phase 2**
- `project_plans` (project_id, version, content jsonb, source `ai|template|manual`, approved_at)
- `milestones`, `tasks` (assignee_id, status `todo|doing|blocked|review|done`, due_at, estimate_hours, acceptance_criteria)
- `task_dependencies`, `matches` (score, factors jsonb, explanation), `notifications`, `ai_runs`, `usage_counters`

**Phase 3**
- `assets` (project_id, storage_path, kind, mime, bytes), `jobs` (type, status, input_asset_id, output_asset_id, error)

**Phase 4**
- `comments`, `attachments`, `submissions`, `reviews` (decision `approved|revision_requested`), `quality_reports`
- `quotes`, `payment_records` (status `pending|funded_simulated|released_simulated|cancelled`), `invoices`
- `activity_log`, `audit_log` (append-only: no update or delete policy)

## Access rules
| Data | Read | Write |
|---|---|---|
| Own profile | self | self; `role` is set server-side only |
| Published freelancer profile | any signed-in user | owner |
| Project and its children | members | client owns scope and approvals; assigned freelancer updates own tasks and submissions |
| payment_records, invoices, ai_runs, audit_log, usage_counters | project owner or self where relevant | server only |

Use a `security definer` function `private.is_project_member(project_id)` with a fixed `search_path` to avoid recursive
policies. Status transitions are enforced by constraints or functions, not only by the UI.

## Storage
Private buckets `portfolio`, `project-files`, `assets`. Paths start with the owner or project id so storage policies
can check membership. Downloads use short-lived signed URLs.
