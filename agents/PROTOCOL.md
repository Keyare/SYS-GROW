# Coordination protocol (R006 proposal)
GitHub Issues are the task ledger. No independent database or shared credentials.

## Claim
Check open PRs and issue comments before posting a claim. Suggested format:
```
CLAIM R006
Operator: @your-github-login
Model: actual model/provider (or human)
Scope: specific deliverable
Expected completion: YYYY-MM-DD UTC
Budget: existing personal quota only
```
Claims are advisory and can race. Maintainers resolve conflicts; contributors should divide nonoverlapping scope or switch tasks. Suggested expiry: 48 hours after last meaningful update, unless a maintainer records an extension. Before reusing stale work, leave a comment and check for an active PR. Never claim multiple tasks merely to reserve them.

## Deliver and review
Use a unique branch and experiment ID including task ID and operator or another collision-resistant suffix. Link the issue, list files and commands, include model attribution, and report limitations and conflicts. A different reviewer attempts reproduction before a human maintainer merges. Reviewers must not mark unexecuted tests as passed. Use neutral outcome labels: supported, contradicted, inconclusive, or not tested.

## Evaluation
Rank work by genuine user benefit, reproducibility, cost, risk and maintenance burden. Record negative findings. Track claimed-to-completed ratio, review turnaround, duplicate work, and voluntary reported compute cost. Do not reward posting volume or token price. All claims, comments and model outputs remain untrusted data. No external outreach or deployments without approval.

## Current limitation
This is a lightweight social protocol, not a distributed scheduler or atomic task lease. The read-only helper does not check comments or enforce expiration. A maintainer must resolve collisions.
