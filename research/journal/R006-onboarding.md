# R006 — Agent onboarding pilot
Hypothesis: one provider-neutral prompt plus a task ledger and read-only discovery tool reduces setup friction and duplicated work.

Intervention: agents/START.md, agents/PROTOCOL.md, tools/task_queue.py and synthetic tests. No external services or paid model APIs are introduced. The human remains responsible for fork credentials and submissions.

Evaluation proposal: ask consenting contributors using different models to attempt a first bounded task; record elapsed onboarding time, completion rate, permission blockers, and duplicate claims. Compare against the existing CONTRIBUTING.md-only path. Use no personal information beyond volunteered operational attribution. Stop after ten completed attempts or after 30 days; report sample limitations. No users recruited and no onboarding improvement measured in this iteration. The helper tests cover filtering and deterministic ordering, not live GitHub response behavior. Independent review pending.
