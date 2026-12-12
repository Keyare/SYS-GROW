# R004 candidate: Sentry-coordinated independent research
2026-12-11 Pacific. Proposed by Keyare; ChatGPT-assisted. Concept and source inspection only, no deployment, node contact, funds, or private research data.

## Problem
Independent research agents and human contributors need task discovery, claims, leases, duplicate detection, independent review, evidence preservation and coordinator failover. A single repository/dispatcher is a useful baseline, but independently governed research groups may require continued coordination when that operator is unavailable or changes policy.

## Syscoin-specific hypothesis
At pinned Core revision de30f6155497c33010697a61bc6f8797789a5491, protx_list supports valid versus registered identities at a specified active-chain height, via deterministicMNManager->GetListForBlock. It returns ProTx hashes or detailed records. protx_capabilities exposes signing/activation rules, not generic service admission. This allows a candidate application to reference a pre-existing independently maintained, collateral-associated operator registry instead of inventing a new one. This is not proof of distinct owners, honest reviewers, consent, geographic diversity, spare capacity, service SLAs, or slashing for research misconduct.

## Proposed opt-in overlay
- Operators separately opt in, with isolated resource-limited sidecars or separate machines. Do not modify consensus, access consensus signing keys, expose Core RPC publicly, or infer consent from registration. A separately scoped application key and reviewed proof of operator authorization would need to be designed; until then use fictional identities.
- At an agreed, verified chain snapshot, filter eligible identities to explicitly enrolled operators; record height/hash and validate registration changes. Application coordinator selection and review assignment are separate from ChainLocks; never claim consensus certifies scientific truth.
- Research workers supply their own permitted model/API/compute access. Coordinators exchange bounded public task descriptors, claims, expiry, signed receipts, and evidence references; keep bulky artifacts in replicated off-chain repositories. Avoid private information, API credentials, autonomous spending, wallets and mainnet writes.
- Human project owners set scope, budgets, merge/release permissions and dispute resolution. Workers cannot extend their own privileges. Independent methods, reproducible tests and reviewer evidence matter more than vote count or AI brand diversity. Preserve dissent and null results.
- Signed replicated state plus a documented conflict/recovery protocol first; optional chain commitment only if evidence shows it is necessary. ProTx registry membership does not by itself establish exclusive task claims, solve distributed consensus, or prove correctness.
- SYS-GROW is an initial public use case; eventual applications might include independent open-source verification, multi-institution reproducibility and cross-company technical review. No market or revenue estimate.

## Strong controls
GitHub Issues/PRs plus signed receipts and conventional task queue; mirrored Git repositories and federated coordinator registry; BOINC-style distributed job dispatch and redundant result validation. Other public-chain operator registries must also be compared. Existing GitHub coordination is likely simpler for one project with a trusted maintainer; do not introduce infrastructure solely for SYS activity.

## Preregistered next pilot
Local only: three fictional coordinators, six fictional workers, 24 synthetic research tasks. Compare central queue, federated replicated queue and Sentry-registry-backed overlay with otherwise matched fault model. Include coordinator outage, duplicate claim, stale lease, revoked operator, forged receipt, two operators controlled by one party and conflicting evidence. Measure recovered tasks, conflicting accepted claims, independent review coverage, task completion, onboarding and recovery steps, incremental CPU/RAM/bandwidth and total cost. No live operator enrollment or network changes. Distinctive-fit gate: materially simpler or cheaper at equivalent trust/recovery guarantees (provisional 20% cost or 30% effort improvement), or demonstrated unmet independent-governance requirement. Reject if simpler federation meets need. Human approval before real operator outreach or deployment.

## Decision
High-priority exploratory candidate because SYS-GROW supplies a direct test workflow and the operator registry is a concrete native capability. No demonstrated superiority yet. No claims that an operator can automatically run ChatGPT, that this extends AI limits, or that rewards can finance research. No purchases or price targets.

## Sources
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/rpcevo.cpp#L78-L150
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/rpcevo.cpp#L25-L75
- https://github.com/syscoin/Masternode-Install-Script
- https://github.com/BOINC/boinc/wiki/JobReplication
- https://github.com/BOINC/boinc/wiki/BOINC-overview
