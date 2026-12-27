# Frontend design system

## Direction
Premium, calm, precise. Dark graphite base, electric blue for action, violet only to mark AI activity. It should read
as a working tool for serious buyers, not a generic AI dashboard.

## Tokens
Defined in `apps/web/src/app/globals.css`: `background`, `card`, `popover`, `primary` (blue), `ai` (violet),
`success`, `warning`, `destructive`, `border`, `chart-1..5`. Use tokens, never raw hex in components.
The app is dark-only for now. Contrast still needs checking with real screens (not yet audited).

## Type and layout
Geist Sans and Geist Mono. Sentence case. 4 px spacing scale, radius 0.5 rem. Tables and forms are dense and flat.
Glass effects only on overlays and the hero.

## Components
shadcn/ui first (installed: button, card, input, label, textarea, badge). Add with
`pnpm dlx shadcn@4.24.1 add <name>` from `apps/web`. Copy from 21st.dev or Hairline only after reading the code,
checking the licence (Hairline Pro blocks are paid) and mapping colours to tokens.

## 3D
Allowed: landing hero, project dependency view, talent network, AI orchestration view, asset preview.
Not allowed: forms, tables, ordinary task management.
- Load through `next/dynamic` with `ssr: false` (see `components/three/hero-scene-loader.tsx`).
- Respect `prefers-reduced-motion`; give every meaningful scene a text or list equivalent.
- `dpr` capped at 2; pause off-screen; keep models under about 5 MB with Draco or Meshopt.

## Tooling
| Tool | Where | Status |
|---|---|---|
| shadcn MCP | Claude `.mcp.json`, OpenCode `opencode.jsonc` | handshake verified, 7 tools |
| Hairline MCP (`https://hairlineui.com/api/mcp`) | both | verified, 7 tools, no account for free items |
| 21st.dev MCP (`https://21st.dev/api/mcp`) | both (disabled in OpenCode) | **needs your sign-in** (returned 401) |
| Playwright MCP | OpenCode (Claude already has a plugin) | verified, 25 tools |
| Hallmark skill (MIT) | `.opencode/skills/hallmark`, linked into `.claude/skills` | loads in OpenCode |
| Unslop skill (CC-BY-4.0, keep attribution) | same | loads in OpenCode |

Hallmark comes from `Nutlope/hallmark`; the `mHalo/hallmark-skill` link is an empty fork.
Skill use: Hallmark when designing a new screen, Unslop when reviewing it. These tokens override either skill's taste.

## Marketing and concept art
Google Gemini and Google Flow (web apps, manual use) for still images. No API integration. Label concept art as
such, and never present it as a product screenshot.

## Not used
**Astryx** (Meta): built on StyleX, which would add a second styling system. Revisit only if Tailwind is replaced.
