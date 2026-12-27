# ORKESTR

![Concept art: a lattice of connected blue and violet nodes](docs/assets/hero.jpg)

**AI-coordinated work. Human-powered execution.**

ORKESTR is an AI-native project execution platform. A business describes the outcome it needs; AI turns that into a
structured project, recommends professionals, coordinates tasks, monitors delivery and assists quality review.
People do the work.

> **Status: early development.** The environment, documentation and app scaffold are in place. No product features
> are built yet. Payments will be simulated in the first version.

## How it will work

![Concept art: a request becomes a checklist, then a team, then a delivery](docs/assets/flow.jpg)

```mermaid
flowchart LR
  A[Describe the outcome] --> B[AI drafts scope, tasks, budget, risks]
  B --> C[Client edits and approves]
  C --> D[Matched freelancers, with reasons]
  D --> E[Coordinated delivery]
  E --> F[Quality report, revisions, approval]
```

## Six modules, one project

| Module | What it does |
|---|---|
| Project planner | Request → scope, deliverables, tasks, milestones, dependencies, timeline, budget estimate, skills, risks |
| Talent intelligence | Profiles, portfolios, availability, pricing, matching with explanations |
| Project coordinator | Assignment, progress, deadlines, blockers, next actions, project health |
| Collaboration workspace | Comments, files, submissions, revisions, approvals, activity |
| Quality engine | Requirement checklists, missing-item detection, structured reports |
| Commercial engine | Quotes, platform fees, milestone records, simulated payment status, invoices |

## 3D asset

![Render of a network hub: a faceted core joined to six spheres](docs/assets/network-hub.png)

[Rotate it in 3D](docs/assets/network-hub.stl) (simplified preview) · [Full GLB](docs/assets/network-hub.glb)

Shape generated with [Hunyuan3D 2.0](https://huggingface.co/spaces/tencent/Hunyuan3D-2) from a hand-drawn concept
image; the colour in the render is added afterwards. Its
[licence](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/blob/main/LICENSE) does not allow use or display of outputs
in the European Union, United Kingdom or South Korea.

## Stack

Next.js 16 · React 19 · TypeScript · Tailwind CSS 4 · shadcn/ui · Three.js with React Three Fiber and Drei ·
Supabase (Postgres, Auth, Storage, Row Level Security) · AI SDK with Zod · Vitest · Playwright

Heavy models (3D, speech, video) run on cloud GPUs behind adapters, never inside the web app.

## Quick start

Needs Node 24, pnpm 11 and git. No GPU or Docker required.

```bash
git clone https://github.com/sinhaaditya5/orkestr-platform.git
cd orkestr-platform
source scripts/env.sh          # keeps caches and tool state inside the folder
pnpm install
pnpm dev                       # http://localhost:3000
```

Checks:

```bash
pnpm verify                    # lint, typecheck, unit test, build
(cd apps/web && pnpm exec playwright install chromium)
pnpm test:e2e
```

## Coding agents

| Role | Tool |
|---|---|
| Planning, architecture, review | Claude Code |
| Implementation | OpenCode 2 → local OmniRoute gateway → open-weight models |

Install the local agent tools:

```bash
(cd tools/agent && npm ci --ignore-scripts --include=optional && node node_modules/@opencode/cli/postinstall.mjs)
```

Then follow [docs/OPENCODE_SETUP.md](docs/OPENCODE_SETUP.md). The next implementation task is in
[docs/OPENCODE_HANDOFF.md](docs/OPENCODE_HANDOFF.md).

## Layout

```text
apps/web/        Next.js app
supabase/        config, migrations, seed
tests/e2e/       Playwright
docs/            product and engineering documents
scripts/         gateway, agent launcher, asset vendoring
tools/agent/     pinned OpenCode and OmniRoute
packages/  services/  infra/    reserved, empty for now
```

## Roadmap

1. **Foundation:** auth, database, dashboards, project creation and workspace
2. **AI execution:** planner, matching, coordinator, health
3. **3D and creative AI:** GLB viewer, job system, first image-to-3D adapter
4. **Commercialisation:** collaboration, quality review, simulated payments, production

Details in [docs/DEVELOPMENT_PLAN.md](docs/DEVELOPMENT_PLAN.md).

## Documentation

[Product](docs/PRD.md) · [Technical](docs/TRD.md) · [Architecture](docs/SYSTEM_ARCHITECTURE.md) ·
[Database](docs/DATABASE.md) · [API](docs/API.md) · [Product AI](docs/AI_ARCHITECTURE.md) ·
[Coding models](docs/AI_MODEL_STRATEGY.md) · [Model registry](docs/MODEL_REGISTRY.md) ·
[Security](docs/SECURITY.md) · [Design system](docs/FRONTEND_DESIGN_SYSTEM.md) · [ECC](docs/ECC_SETUP.md) ·
[Testing](docs/TESTING_STRATEGY.md) · [Deployment](docs/DEPLOYMENT.md) · [Demo plan](docs/HACKATHON_DEMO.md)

## Third-party material

The images above are AI-generated concept art (Google Gemini and Google Flow), not product screenshots.

`.opencode/` vendors parts of [ECC](https://github.com/affaan-m/ECC) (MIT),
[Hallmark](https://github.com/Nutlope/hallmark) (MIT) and [Unslop](https://github.com/heydamir/unslop) by heydamir
(CC BY 4.0). Licences are in `.opencode/licenses/`.

No licence has been chosen for ORKESTR's own code, so all rights are reserved.
