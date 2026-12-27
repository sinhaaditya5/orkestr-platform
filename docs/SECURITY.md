# Security plan

## Application requirements
| Area | Rule | Phase |
|---|---|---|
| Auth | Supabase Auth; verify the user server-side on every action and route | 1 |
| Authorisation | RLS on every table plus explicit checks; tests with two users proving isolation | 1 |
| Secrets | Server-only env vars; `SUPABASE_SECRET_KEY` never in client code | 1 |
| Input | Zod at every boundary; size limits on text | 1 |
| Uploads | Allow-list of types (png, jpeg, webp, pdf, glb, zip), check magic bytes, size caps, random names, private buckets, short signed URLs, never serve HTML or SVG inline | 1, 3 |
| Rate limits | Per user and IP on auth, AI and upload endpoints | 2 |
| AI output | Schema validation; treated as untrusted text; human approval before effect | 2 |
| Jobs | Legal status transitions only; authenticated callbacks; timeouts | 3 |
| Audit | Append-only log of approvals, role changes, payment status | 4 |
| Errors | No stack traces or provider messages to users; no prompts or keys in logs | all |
| Cost | `ai_runs` totals, daily user caps, provider spend limit, GPU budget alert | 2 |
| Privacy | Privacy notice, data export and deletion before real users; state which AI providers receive briefs | 4 |

## Developer tooling risks
| Risk | Current handling |
|---|---|
| OmniRoute binds to all interfaces by default | `gateway.sh` forces `127.0.0.1`; checked with `lsof`; API key required |
| OmniRoute had a critical remote-code-execution advisory (GHSA-hf57-cqmx-p4gr), patched in 3.8.52 | Pinned 3.8.56. Watch advisories before upgrading |
| One high advisory in OmniRoute's dependencies (DOMPurify, dashboard UI) | Accepted for a localhost-only tool; recheck on upgrade |
| OmniRoute offers many "free" providers and MITM/proxy features | Do not enable them: they send code to unknown parties or intercept TLS |
| Model hosts may retain prompts | Set OpenRouter data-policy settings to exclude training and logging providers before sending real code |
| Vendored skills and prompts are instructions an agent follows | Pinned commits; review the diff on every update |
| Unslop and Hallmark include scripts that drive a browser and write files | Agent must ask before shell commands; never run with `--auto` |
| ECC's plugin auto-approves some commands | Not installed |
| Agent reading secrets | `opencode.jsonc` denies reading `.env` files and `.local/`. A shell command can still reach them, which is why shell asks first |

Gateway secrets live in `.local/omniroute/secrets.env` (mode 600, gitignored). Losing `STORAGE_ENCRYPTION_KEY`
makes stored provider keys unreadable; re-add them.

Report a suspected leak by revoking the key at the provider first.
