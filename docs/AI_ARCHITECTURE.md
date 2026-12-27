# Product AI architecture

This covers models used by the **product**. Models used to write code are in `AI_MODEL_STRATEGY.md`.

## Gateway abstraction (`lib/ai`)
One function, `generateStructured({ task, schema, input })`. Model ids come from env (`AI_MODEL_PLANNER`,
`AI_MODEL_FALLBACK`), so providers can change without code changes. Use a hosted OpenAI-compatible API.

Order: primary model → validate → one repair attempt with the validation errors → fallback model → deterministic
template. Each attempt writes `ai_runs` (task, model, tokens, cost, latency, outcome).

## What the model does and does not do
| Task | Model | Deterministic code |
|---|---|---|
| Planner | Scope, deliverables, tasks, dependencies, risks, skills, effort hours | Cycle check on dependencies, dates, **budget = hours × rate bands + fee** |
| Matching | Writes the explanation | Score from skill overlap, availability, rate fit, experience |
| Coordinator | Phrases next actions | Overdue, blocked and health score rules |
| Quality | Compares submission text and metadata with the checklist | File type and presence checks; a human approves |

The quality engine must say what it could not inspect. In the MVP it does not judge the content of binary files.

## Safety
- Briefs, comments and files are untrusted input: delimit them and give the model no tools that write data.
- Output is rendered as text, never as HTML.
- Per-user daily limits and a monthly spend cap. Set a spend limit at the provider too.
- Matching never uses protected characteristics.

## Model choice
Not yet tested for product tasks. Before Phase 2, run 20 sample briefs through two or three cheap models that support
structured output (for example DeepSeek V4.1 Flash, Qwen3.8 Flash, Qwen3-Coder-Next) and pick on validity rate,
plan quality and cost.
