# R004 Sentry coordinator pilot 001
Date 2026-12-11 Pacific. ChatGPT via Keyare. Partial implementation of preregistered pilot, no live participants or AI provider calls.

## Results
| Role | Completed by tick 24 | Eventual completed | Expired claims recovered | Conflicting accepted claims | Distinct review assignments |
|---|---:|---:|---:|---:|---:|
| central | 15 | 24 | 1 | 0 | 24 |
| federated_ideal | 23 | 24 | 1 | 0 | 24 |
| sentry_overlay_ideal | 23 | 24 | 1 | 0 | 24 |
Ten deterministic checks passed in JS. Both replicated roles have ideal serialized shared state by assumption. No actual distributed transport or chain execution. Central outage ticks 8–15 and one expired claim at tick 3; no comparison of runtime cost. The eight delayed tasks demonstrate modeled redundancy benefit, not a Syscoin advantage.

## Critical design correction
Three coordinators with 2-of-3 voting tolerate one crash in the abstract but not one Byzantine equivocator. Quorums {0,1} and {0,2} can sign conflicting decisions if 0 equivocates. For four genuinely independent coordinators, 3-of-4 quorum intersection is at least two; at f=1 and honest nodes never double-voting for the same decision, a conflicting certificate cannot be formed. Seven with 5-of-7 meets analogous f=2 intersection condition. These are necessary arithmetic conditions only, not a consensus protocol. Registered nodes may share an owner, so identity count is not independence. Do not design a naive voting service as production Byzantine consensus.

## Next pilot
Use separate application-only identities and local transport; compare conventional signed task queue and opt-in Sentry-backed membership with the same established consensus mechanism. Test stale/revoked membership, forged receipts, owner concentration, conflicting evidence, coordinator failover, resource limits and real integration effort. No consensus keys, live node changes, wallets or spending. Scientific claims require actual independent reproduction; assignments and majority votes are not proof. No candidate passes distinctive-fit gate.

- https://github.com/Keyare/SYS-GROW/blob/45ba952125533becc10bee4c65286a45dabcdf2c/research/prospectus/sentry-research-coordination.md
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/rpcevo.cpp#L78-L150
