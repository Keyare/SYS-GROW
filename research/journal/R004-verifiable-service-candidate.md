# R004 — Killer-app candidate: pay for verifiable digital results
2026-12-12 Pacific; GPT-6.2 via Keyare. Targeted candidate screen, not a divergent ideation cycle. No deployment, funds, wallet, Sentry app, outreach, token issuance or financial recommendation.

## User job and narrow initial market
Buy a digital service from an unfamiliar independent provider without maintaining accounts and balances everywhere or paying for objectively incorrect results. Start with public-data transformations and computational results with an exact machine-verifiable specification. Consumer-facing example: obtain a machine-checkable comparison of public product specifications; do not claim proof of physical condition, truthful input, or subjective quality. AI agents and existing software integrate an open API. Invoices, limits, recovery and ordinary-currency display are requirements; no mandatory token exposure. Service-provider payment rails and compliance unresolved; no real escrow built. A future receipt may bind program, input commitment, result, price terms and acceptance conditions. Use synthetic/public nonpersonal inputs only; no public proprietary or personal data.

## Evidence and strong competition
Pew Nov 2025 reports about one third of US adults have experienced an online shopping scam; this broad measure is not evidence of demand for proof-based API commerce. FTC April 2026 identifies shopping scams as the most reported social-media scam type. Cloudflare Sept 30 2026 Monetization Gateway closed beta describes four production use cases and Base USDC settlement. x402 auth-capture specifies escrow and refunds. VCAP IETF internet-draft already proposes verification-conditioned settlement (not an adopted standard). Boson x402 escrow schema includes disputes. Brevis describes ProverNet and verifiable inference. Stripe and ordinary API billing/escrow remain strong incumbents. Generic marketplace, escrow or x402 adapter is not distinctive. No demonstrated buyer willingness to pay for cryptographic proofs; no assumption of agent adoption. Proofs cannot verify factual inputs or subjective deliverables; conventional checks likely cheaper for simple jobs.

## Specific technical differentiator and readiness
Release Core v5.1.3; launch 1b3fbed971ce8ef2e7df536a0ade8cc193a935cc. Pinned master transaction.h:69–74 defines 2 MiB blob, 32/block, 6h nominal expiry. Released Geth v5.1.0 73b431a9e695948ab6b2c483641e0b350a13972c contracts.go:1212–1226 native membership lookup only; PR42 consistency repair pending in prior audit. Launch 6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd. Open draft PR48 (8db7e8ae02fbd592e162ff943d1850b5a6f6d3b1) is a read-only CLI qualification tool, not consensus proof validation. PR49 (fa4522f56ed5a924c0f95e60914a6c1ddab0dcd7) author reports private chain 31337 authenticated reference calldata of 740 bytes for 64,726-byte GKR wire, with 4,407,106 gas for relay and genuine receipt callback under private schedule; prior paired metadata, typed content key and inclusion proof required, and missing archive fails closed. Not independently reproduced, public configs unchanged. zkSYS v0.24.5, launch 493d43f7d12ea7925c373e27d4e7c37b3ac45e44. PR428 private direct-settlement draft, funded transfers and exact proof acceptance open; PR439 recoverable publisher requires matching Core PR632 and persistent journal. Pinned V32 deployment plan draft. Do not generalize rollup batch proof reference to arbitrary app-level computations. No public activation, runtime proof or deployable application assumption. Source audit PR11 remains authoritative for prior call-site/test review.

## Bounded arithmetic
Hypothesis: the reported private reference encoding reduces inline proof calldata by at least 90%, but not necessarily total cost. Predeclare four arithmetic checks and five extra-cost scenarios; stop after computation. Reported 64,726 vs 740 bytes, 63,986 bytes removed, 98.86% reduction. With only legacy 4/16 gas per zero/nonzero calldata byte (EIP2028), theoretical gross savings bounds 247,064 to 1,032,656 gas. Actual encoding composition, transaction gas floor (EIP7623), reference verification gas, PoDA publication/archival costs, proving, batching, verification alternatives and conversion ignored. The 4,407,106 reported gas is not paired with a comparable inline total. No measured net cost. If reference overhead exceeds 1,032,656 gas under that isolated legacy model, it cannot save gas; this says nothing about whole-system costs. Executed four assertions. No actual chain or proof execution.

## Gate and decision
Keep one conditional killer-app candidate, not an endorsed product. Start with an exact deterministic workload for which redundant independent verification is expensive, compare ordinary local validation/signed API, conventional escrow, x402 and existing zk proof APIs/aggregators. Use same trust, completion, privacy, recovery, latency and data retention requirements. Measure actual accepted result cost, failure/recovery, p95 latency, user willingness to pay, repeat integrations and incremental genuine SYS fees. Require independently reproducible >=20% lower full lifecycle cost or >=30% less integration work, or a critical unmet requirement. These thresholds are analyst-selected, not market evidence. If application-level proof settlement cannot use qualified native publication path, or standard alternatives meet need cheaply, reject chain integration. No real purchases or participants until approval. A payment rail cannot guarantee correct external facts. Candidate ranking qualitative only.

## Sources
- https://blog.cloudflare.com/monetization-gateway-beta/
- https://github.com/x402-foundation/x402/blob/main/specs/schemes/auth-capture/scheme_auth_capture_evm.md
- https://www.ietf.org/archive/id/draft-stone-vcap-01.html
- https://github.com/bosonprotocol/x402-escrow-schema/blob/main/02-flows.md
- https://blog.brevis.network/2026/05/07/brevis-and-allora-verifiable-inference-for-decentralized-ai/
- https://www.pewresearch.org/short-reads/2025/11/19/about-a-third-of-americans-say-theyve-had-an-online-shopping-scam-happen-to-them/
- https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2026/04/reported-losses-scams-social-media-eight-times-higher-2020
- https://github.com/syscoin/go-ethereum/pull/48
- https://github.com/syscoin/go-ethereum/pull/49
- https://github.com/syscoin/zksync-os-server/pull/428
- https://github.com/syscoin/zksync-os-server/pull/439
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/core/vm/contracts.go#L1212-L1226
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-mainnet-deployment-plan.md
- https://eips.ethereum.org/EIPS/eip-2028
- https://eips.ethereum.org/EIPS/eip-7623
