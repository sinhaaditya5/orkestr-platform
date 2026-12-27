# Product requirements

## Problem
Businesses that need project work must write the brief, split it into tasks, find people, chase progress and judge
quality themselves. Freelancers get vague scopes and unclear acceptance criteria.

## Product
The client describes an outcome. ORKESTR produces a structured, editable project, recommends people, tracks
delivery and checks submissions against agreed requirements. **AI proposes; people decide.**

## Users
- **Client:** small business or founder without a project manager.
- **Freelancer:** independent professional who wants a clear scope and fair acceptance rules.
- **Admin:** the founder, moderating profiles and watching usage and cost.

## MVP wedge (assumption to validate)
Start with one kind of work, fixed-scope digital projects (websites and brand/3D asset packs), with a hand-picked
group of freelancers. A two-sided marketplace is hard to seed; the planner and workspace are useful to one client and
one freelancer even without marketplace liquidity.

## Modules and MVP scope
Every module hangs off one `project`.

| Module | MVP | Later |
|---|---|---|
| Planner | Request → scope, deliverables, tasks, milestones, dependencies, timeline, budget range, skills, risks. Client edits and approves. | Learning from past projects |
| Talent | Profiles, skills, portfolio, availability, rate; scored matching with explanations; invitations | Verification, reputation, search at scale |
| Coordinator | Assignment, status, deadlines, blockers, next action, health score | Automated chasing, calendar sync |
| Collaboration | Comments, uploads, submissions, revisions, approvals, activity feed | Real-time co-editing, video |
| Quality | Requirement checklist per deliverable; AI report of gaps; human approval | Format-specific analysers |
| Commercial | Quote, platform fee, milestone records, **simulated** payment status, invoice view | Real payments through a licensed provider; no own escrow |

## Core journey
1. Client signs up and describes the outcome.
2. AI drafts the plan; client edits and approves it.
3. System recommends freelancers with reasons; client invites one.
4. Freelancer accepts, works tasks, submits deliverables.
5. Quality report lists met and missing requirements.
6. Client requests revision or approves; milestone moves to simulated "released".

## Acceptance criteria (MVP)
- A new client gets an editable plan from a paragraph in under 60 s, or a clearly labelled template if AI is unavailable.
- No user can read another organisation's project (tested).
- Every match shows why. Every AI result is labelled and editable.
- The journey above passes as an end-to-end test.

## Success signals
Share of AI plans approved with small edits; time from request to first accepted freelancer; share of milestones
approved within one revision; client willingness to pay a platform fee.

## Non-goals
Real money movement, payroll, legal contracts, native mobile apps, running GPU models on our own hardware.

## Open questions for the founder
Which country first? (affects payments, tax, privacy and model licences) Which first project category? Who are the first ten freelancers?
