# Deployment (nothing is deployed yet)

## Environments
| | Web | Database |
|---|---|---|
| Development | local `pnpm dev` | Supabase dev project |
| Preview | Vercel preview per branch | the same dev project, never production |
| Production | Vercel | separate Supabase project |

## Steps when Phase 1 is ready
1. Create the Supabase project; `pnpm exec supabase login`, `link`, `db push`. Review the SQL before pushing.
2. Import the GitHub repo in Vercel with root directory `apps/web`.
3. Set env vars from `.env.example` per environment.
4. Configure Auth redirect URLs.

## Plan limits
- Vercel Hobby is for non-commercial use only; commercial use needs Pro or Enterprise.
- Supabase Free pauses projects with low activity over 7 days (0.5 GB database, 1 GB storage, two projects).
  Wake it before a demo.

## GPU (Phase 3)
A serverless GPU host (compare Modal, RunPod, Replicate, HF Inference Endpoints on price, cold start and licence
terms at that time). Scale to zero; set a hard budget. Colab is not a deployment target.

## Release checklist
`pnpm verify`, e2e, migration reviewed, rollback plan (redeploy previous build; forward-fix migrations), env vars set, spend limits on.
