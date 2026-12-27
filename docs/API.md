# API design (planned, not implemented)

Every entry authenticates, authorises against the project, validates with Zod and returns
`{ ok: true, data } | { ok: false, error: { code, message } }`. Codes: `unauthenticated`, `forbidden`, `invalid`,
`not_found`, `conflict`, `rate_limited`, `ai_unavailable`.

## Server Actions
| Phase | Actions |
|---|---|
| 1 | `updateProfile`, `saveFreelancerProfile`, `createProject`, `updateProject` |
| 2 | `approvePlan`, `updateTask`, `assignTask`, `inviteFreelancer`, `respondToInvite` |
| 4 | `addComment`, `submitDeliverable`, `reviewSubmission`, `createQuote`, `setPaymentStatus` (simulated) |

## Route Handlers
| Phase | Route | Purpose |
|---|---|---|
| 2 | `POST /api/projects/:id/plan` | Generate a draft plan |
| 2 | `POST /api/projects/:id/matches` | Score freelancers, write explanations |
| 2 | `GET /api/projects/:id/health` | Health and next actions |
| 3 | `POST /api/uploads/sign` | Signed upload URL after type and size checks |
| 3 | `POST /api/jobs`, `GET /api/jobs/:id` | Create and poll GPU jobs |
| 3 | `POST /api/jobs/:id/callback` | Adapter result, HMAC-signed, idempotent |
| 4 | `POST /api/submissions/:id/quality` | Generate a quality report |

## GPU adapter contract
`POST {endpoint}/run` `{ jobId, type, inputUrl, outputUploadUrl, callbackUrl }` → `202`. `GET {endpoint}/health`.
Bearer token on calls; HMAC on callbacks. Every model behind the same contract.
