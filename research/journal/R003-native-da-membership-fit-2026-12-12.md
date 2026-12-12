# R003/R004 — Native publication membership: distinctive mechanism, readiness blocker
2026-12-12 Pacific; GPT-6.2 via Keyare. Bounded audit extending PR #11. No Sentry applications, live execution, money, wallets, deployment or outreach.

## Source-first finding
sysgeth release v5.1.0 resolves to 73b431a9e695948ab6b2c483641e0b350a13972c. core/vm/contracts.go:152,174,1212–1226 exposes 0x63 in Rollux/Nexus precompile maps: exactly 32 input bytes, returns ReadDataHash; params/protocol_params.go:171 charges 1400 precompile gas. Released rawdb/accessors_chain.go:38,805–840,921–928 uses a 50001-block retention index and returns matching digest or empty bytes. Master 8b32566e0c4305dcaf07c1753e9f336db4a25d88 core/blockchain.go:1506–1530 registers hashes from paired Core connect metadata. This is a native cross-layer membership lookup, not proof of publisher identity, publication deadline, payload retrieval, correctness or finality. A hash can be published by anyone; signed context and canonical inclusion evidence remain needed.

Core master de30f6155497c33010697a61bc6f8797789a5491 transaction.h:69–74 defines 2 MiB, 32 blobs/block, 6h nominal expiry and 2h mandatory recent data window. validation.cpp:2508–2595 checks recent whole payloads and hash validity. Core source test feature_nevm_data.py:41–103 retrieves max blobs from five nodes and checks scaled block size; not run here. 150s target spacing implies 50001 NEVM blocks about 86.8 days if cadence is paired and target achieved, not a guaranteed wall-time retention period. Membership and data availability are distinct.

## Readiness blocker
Release rawdb stores one presence byte per digest; deleting an earlier block deletes that key even if later block also listed same digest. HeaderChain additionally caches positives. This is a source-level risk, not confirmed live behavior or an exploited vulnerability; full execution context may constrain duplicates. Open upstream PR #42 repairs this with refcounts, persisted authoritative state, error propagation and expiry/rollback/restart tests. Launch integration 6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd contains refcount implementation and TestDataHashIndexDuplicateExpiryRollbackAndRestart (line 145), but it is not release or runtime proof. Do not depend on membership for irreversible application actions until independently qualified. Synthetic 3-block window abstracts legacy key deletion and reference counting; 5 assertions pass; after first occurrence expires, legacy loses a still-present duplicate. This is not upstream execution or independent reproduction of an upstream bug.

## Distinctive fit compared with alternatives
Ethereum EIP-4844 BLOBHASH exposes versioned hashes in the current transaction only. Later independent contracts can use stored registries, receipt/beacon inclusion proofs (EIP-4788), or other verification architecture. ERC-8180 proposes blob-authenticated messaging with event-only registration; no storage writes required for indexer discovery, so do not charge every Ethereum workflow for a storage registry. Native Syscoin lookup potentially eliminates an application-owned registration store for later on-chain membership checks when publication already occurred in Core. A naive cold new storage slot costs 22100 gas and a cold read 2100 per item (EIP-2200/2929); native precompile component 1400 gas. Arithmetic only, not equivalent full workflow benchmark. Batched Merkle roots, same-transaction execution, event-only feeds, and rollups may be cheaper. Need equivalent expiry, proof semantics, calldata, fees, archive, finality, cross-layer publishing, integration, recovery and operator costs.

Raw capacity alone not compelling: Core source ceiling 64 MiB per 150s target = 0.427 MiB/s, Ethereum BPO2 max 21 raw 128 KiB blobs per 12s = 0.219 MiB/s; both ideal ceilings, exclude occupancy, encoding, missed blocks, confirmation, real throughput. Celestia Mainnet Beta v11 reports ~3s blocks, 32 MiB block ceiling, approximate usable regular blob capacity 31,587,866 bytes, plus Fibre (v10) supports 128 MiB minus 5 bytes and default 4h shard retention with validator attestations; not an equivalent security guarantee. Neither raw size nor short retention is unique. No live benchmarking.

## Human-facing candidate: public safety notices as executable events
FDA documents continued distribution of recalled products even after notification; timely response is a real need, not proof of demand for this architecture. Speculative workflow: manufacturer/regulator publishes a signed public recall manifest, retailers independently retrieve and validate its contents and issuer, verify canonical publication, then trigger local inventory hold or generate audit receipts. Other candidate public news corrections and software disclosures. Ordinary signed feeds, existing official recall APIs, retailer inventory controls and durable mirrors are strongest baseline. Do not use an untrusted digest or lack of registration as product safety evidence. No public personal data. A native precompile is useful only if independent parties actually need a shared programmable publication gate; local notification alone requires no blockchain. No mandatory wallet or token for shoppers. No product recommendation.

## Proposed next gate
Read-only RPC verification of 0x63 return for independently located known and absent digest at pinned canonical head, with separate raw payload retrieval and reorg/duplicate-expiry regtest on released and candidate revisions; no live writes. Stop if access unavailable or upstream repair not qualified. Compare full cost and p95 completion against Ethereum registry/batched root/receipt proof, signed mirrored feed and Celestia + settlement combination. Require actual need for independent programmable gate, equivalent security/retention, and independently reproduced >=20% lifecycle cost reduction or >=30% integration effort reduction or critical requirement alternatives cannot meet. Unknown inputs are not zero.

## Dated readiness matrix delta
| Capability | Released/source | Candidate | Live verified |
|---|---|---|---|
| Core whole-payload PoDA | v5.1.3 latest; pinned master validation and test source | launch 1b3fbed971ce8ef2e7df536a0ade8cc193a935cc; PR648 open | no |
| NEVM native membership | v5.1.0 pinned release, 1400 gas; legacy presence design | launch and PR42 refcount repair/test code | no |
| Direct proof verification from PoDA | not established in release | Geth PR48/49 open | no |
| zkSYS | v0.24.5 latest; V32 draft deployment plan from previous audit | launch 493d43f7d12ea7925c373e27d4e7c37b3ac45e44, PR441–445 open | no |
| PQ application dependency | no production qualification established | Core open PQ changes | no |
Core recent CI 48940806986/48940806917 no conclusion; Geth 43498275712 cancelled, 43300296131 successful on different head; zkSYS 48955598099 no conclusion, 48939723702 cancelled. No test execution inferred from these statuses. R001 live measurement outstanding; R002 preflight can add safe lookup probe; R003 update here; R004 retain conditional programmable publication hypothesis, no product promotion; R005 fee demand unmeasured.

## Sources
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/core/vm/contracts.go#L1212-L1226
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/params/protocol_params.go#L171
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/core/rawdb/accessors_chain.go
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/core/headerchain.go
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/core/blockchain.go#L1506-L1530
- https://github.com/syscoin/go-ethereum/pull/42
- https://github.com/syscoin/go-ethereum/blob/6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd/core/rawdb/accessors_datahash_test.go
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/validation.cpp#L2508-L2595
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L524-L530
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/test/functional/feature_nevm_data.py#L41-L103
- https://eips.ethereum.org/EIPS/eip-4844
- https://eips.ethereum.org/EIPS/eip-4788
- https://eips.ethereum.org/EIPS/eip-2200
- https://eips.ethereum.org/EIPS/eip-2929
- https://eips.ethereum.org/EIPS/eip-8180
- https://github.com/ethereum/consensus-specs/blob/master/configs/mainnet.yaml
- https://docs.celestia.org/operate/networks/mainnet-beta/
- https://docs.celestia.org/build/post-retrieve-blob/fibre/limits/
- https://www.fda.gov/food/recalls-outbreaks-emergencies/fda-calls-food-industry-leaders-strengthen-recall-compliance-and-ensure-recall-effectiveness
