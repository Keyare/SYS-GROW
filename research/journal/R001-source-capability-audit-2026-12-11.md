# R001 follow-up: source-first capability audit
2026-12-11 Pacific / 2026-12-12 UTC. ChatGPT via Keyare. Public upstream only, read-only. User requested latest source rather than website descriptions. No exact Bacon repo or branch found in installed or public Syscoin repository searches; exact URL unresolved.

## Pinned evidence
- Released Core v5.1.3 (release commit ff8df9b44d603faf3cf78af28c633a066a8ec9a7, published 2026-11-02): https://github.com/syscoin/syscoin/releases/tag/v5.1.3
- Master de30f6155497c33010697a61bc6f8797789a5491 (2026-11-02).
- Launch integration d46eb8868f5c8dd6848e48a3ef10605975ea128f (2026-12-12 02:19:20 UTC): https://github.com/syscoin/syscoin/commit/d46eb8868f5c8dd6848e48a3ef10605975ea128f
- Geth default branch 8b32566e0c4305dcaf07c1753e9f336db4a25d88 (2026-10-23), reverted DA inclusion locator: https://github.com/syscoin/go-ethereum/commit/8b32566e0c4305dcaf07c1753e9f336db4a25d88
- zksync-os-server main 58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e (2026-12-04), release 0.24.6 merge: https://github.com/syscoin/zksync-os-server/commit/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e

## Capability matrix
| Capability | Evidence | Classification |
|---|---|---|
| NEVM | v5.1.3 src/kernel/chainparams.cpp lines 203,208: chain 57, start 1317500 | Released, activation configured; live RPC not verified here |
| PoDA | same file line 218: start 1586000; transaction.h 69–78 | Released, activation configured |
| Bridge V2 | same file line 216: 2292816 | Released, activation configured; live bridge state not measured |
| BTCC | same file line 213: max int | Released groundwork, public activation disabled |
| PQ ChainLocks | launch src/consensus/params.h 110,121: activation/preparation max int; PR #609 in review | Development, public activation unset |
| SHRINCS payment | launch doc/shrincs-payments.md, PRs #633/#634 | Development, public activation unset; do not fund candidate outputs |
| SHRINCS operator/owner | PRs #635/#637/#639/#642/#646/#647 | Staged or experimental; inspect call sites before claiming availability |
| PoDA recovery/durability | launch commit d46eb886, changed src/services/nevmconsensus.cpp, validation.cpp, blockstorage.cpp, test/functional/feature_poda_recovery.py | Integrated development code; not a released capability at this pin |
| Idempotent PoDA publication | PR #632, head 8bd593988660f9ff974ca18a6fb30c19f5c07151 | Proposed wallet RPCs; not assumed available on mainnet |
| zkSync OS server | pinned main commit above | Source release metadata only; actual deployed zkSYS stack, proof type, settlement and configuration not verified |

Source links:
- https://github.com/syscoin/syscoin/blob/v5.1.3/src/kernel/chainparams.cpp#L203-L218
- https://github.com/syscoin/syscoin/blob/v5.1.3/src/primitives/transaction.h#L69-L78
- https://github.com/syscoin/syscoin/blob/d46eb8868f5c8dd6848e48a3ef10605975ea128f/src/consensus/params.h#L110-L121
- https://github.com/syscoin/syscoin/blob/d46eb8868f5c8dd6848e48a3ef10605975ea128f/doc/shrincs-payments.md
- https://github.com/syscoin/syscoin/pull/609
- https://github.com/syscoin/syscoin/pull/648
- https://github.com/syscoin/syscoin/pull/632

## PoDA limits and implications
v5.1.3 transaction.h defines 2,097,152 bytes per blob, 32 blobs, aggregate 67,108,864 bytes, expiry 21,600 seconds, have-data enforcement 7,200 seconds and not-have-data constant 28,800 seconds. These are constants, not achieved throughput, guaranteed retrieval duration, permanent storage, or pricing. Inspect validation and retention call sites, benchmark safely, and account for off-chain persistence. The launch merge adds sidecar durability and recovery tests; no local upstream build or CI verification performed in this iteration. No claim of PQ security or production activation based on a branch name.

## Research pivot
Before generic application development, audit actual PoDA, NEVM and zkSYS interfaces and settlement/proof deployment. Explore whether distributed AI jobs can benefit from independently verifiable computation, temporary batch availability and reproducible commitments, versus signed logs and other DA systems. Never put private prompts or model data on public chains. Establish user need, cost, latency, trust and retention requirements before any deployment. Do not assume Sentry nodes provide arbitrary compute. Revisit R004 with this matrix and R005 with actual consensus reward code. Refresh upstream pins each iteration; separate code existence, test evidence, release, activation and live verification.
