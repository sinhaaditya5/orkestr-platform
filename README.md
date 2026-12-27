# ORKESTR

**AI-coordinated work. Human-powered execution.**

Businesses describe the outcome they need. AI turns it into a structured project, recommends professionals,
coordinates tasks, monitors delivery and assists quality review. People do the work.

Status: development environment only. No product features are built yet.

## Requirements
macOS (Apple silicon), Node 24, pnpm 11, git. No local GPU or CUDA. Docker is not required.

## Setup from a fresh clone
```bash
source scripts/env.sh                       # keeps caches and tool state inside .local/
pnpm install
(cd tools/agent && npm ci --ignore-scripts --include=optional && node node_modules/@opencode/cli/postinstall.mjs)
(cd apps/web && pnpm exec playwright install chromium)
cp .env.example apps/web/.env.local         # fill in when you have Supabase and model keys
pnpm verify
```

## Daily use
| Task | Command |
|---|---|
| Web app | `pnpm dev` |
| Checks | `pnpm verify`, `pnpm test:e2e` |
| Gateway | `./scripts/gateway.sh start` / `status` / `stop` |
| Coding agent | `./scripts/opencode.sh` |

First-time model setup: [docs/OPENCODE_SETUP.md](docs/OPENCODE_SETUP.md).

## Documentation
[PRD](docs/PRD.md) · [TRD](docs/TRD.md) · [Architecture](docs/SYSTEM_ARCHITECTURE.md) · [Database](docs/DATABASE.md) ·
[API](docs/API.md) · [AI architecture](docs/AI_ARCHITECTURE.md) · [Coding models](docs/AI_MODEL_STRATEGY.md) ·
[Model registry](docs/MODEL_REGISTRY.md) · [Security](docs/SECURITY.md) · [Design system](docs/FRONTEND_DESIGN_SYSTEM.md) ·
[OpenCode](docs/OPENCODE_SETUP.md) · [ECC](docs/ECC_SETUP.md) · [Plan](docs/DEVELOPMENT_PLAN.md) ·
[Testing](docs/TESTING_STRATEGY.md) · [Deployment](docs/DEPLOYMENT.md) · [Demo](docs/HACKATHON_DEMO.md) ·
[Handoff](docs/OPENCODE_HANDOFF.md)
