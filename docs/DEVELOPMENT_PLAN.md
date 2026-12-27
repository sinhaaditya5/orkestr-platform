# Development plan

Estimates assume one developer, full time, with coding agents. They are planning guesses, not commitments.
Total 10–13 weeks. Part time, at least double it.

## Phase 1: Product foundation (2–3 weeks)
- **Objective:** a signed-in client can create a project and see its workspace.
- **Dependencies:** Supabase project and keys.
- **Deliverables / features:** auth, roles, design system, landing page, client and freelancer dashboards, freelancer profile, project creation, workspace shell.
- **Database:** Phase 1 tables in `DATABASE.md`, RLS, storage bucket `portfolio`.
- **APIs:** profile and project Server Actions.
- **Tests:** RLS isolation with two users; unit tests for schemas; e2e sign-up → create project.
- **Acceptance:** client B cannot read client A's project; works at 360 px.
- **Risks:** RLS recursion; over-designing the landing page.
- **Done:** `pnpm verify` and e2e pass in CI; deployed preview.

## Phase 2: AI project execution (3 weeks)
- **Objective:** brief to approved plan, matched freelancer, tracked tasks.
- **Dependencies:** Phase 1; model API key; product model evaluation.
- **Deliverables / features:** planner, matching with explanations, invitations, tasks and milestones, coordinator rules, notifications (in-app), project health.
- **Database:** Phase 2 tables. **APIs:** plan, matches, health; task and invite actions.
- **Tests:** schema validation and fallback with a mocked model; scoring unit tests; dependency cycle test; e2e with `AI_DISABLED=true`.
- **Acceptance:** invalid model output never reaches tables; journey works with AI off.
- **Risks:** weak plans, cost, empty talent pool (seed real, consenting freelancers).
- **Done:** 20 sample briefs reviewed and results recorded.

## Phase 3: 3D and creative AI (2 weeks)
- **Objective:** view 3D deliverables; prove one generation adapter.
- **Dependencies:** Phase 1 storage; GPU host account and budget.
- **Functional MVP:** GLB/GLTF upload and viewer (R3F + Drei), job system, adapter contract, **one** TRELLIS.2 adapter behind a feature flag.
- **Future (not promised):** Hunyuan3D (licence), Qwen3-TTS, Wan-Animate, MapAnything.
- **Database:** `assets`, `jobs`. **APIs:** upload signing, jobs, callback.
- **Tests:** type and size rejection; job state machine; adapter contract against a stub; viewer e2e.
- **Acceptance:** a 20 MB GLB loads; a failed job never leaves "running".
- **Risks:** GPU setup time, cold starts, cost, NVIDIA dependency licences.
- **Done:** one real image-to-GLB run recorded, or the flag stays off and the UI says so.

## Phase 4: Commercialisation and production (3–4 weeks)
- **Objective:** deliver, review, approve, record payment, ship.
- **Dependencies:** Phases 1–2; Vercel Pro before commercial use.
- **Features:** comments, submissions, revisions, approvals, quality reports, quotes, fee, simulated payment ledger, invoices, usage limits, monitoring, demo data.
- **Database:** Phase 4 tables. **APIs:** workspace actions, quality route.
- **Tests:** full journey e2e; authorisation tests for money and approvals; upload abuse cases; load check on main pages.
- **Acceptance:** every approval and payment status change is in the audit log.
- **Risks:** scope creep into real payments; privacy obligations with real users.
- **Done:** security checklist in `SECURITY.md` reviewed, production deployed, backup and restore tried once.

## Order for one developer
1 schema + RLS → 2 auth → 3 layout and tokens → 4 profiles → 5 projects and workspace → 6 landing page →
7 AI gateway + planner → 8 plan approval, tasks → 9 matching and invites → 10 submissions and approvals →
11 quality report → 12 quotes and simulated ledger → 13 GLB viewer → 14 jobs + TRELLIS.2 → 15 hardening and deploy.

Collaboration (10–12) comes before 3D: it completes the journey a client would pay for.
