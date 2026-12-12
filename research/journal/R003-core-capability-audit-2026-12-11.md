# R003 — Source-first Syscoin Core capability audit
Retrieved 2026-12-11 Pacific. Latest release API: v5.1.3 (2026-11-02T20:00:28Z); managed client sysgeth 5.1.0 per release notes. Master pinned at de30f6155497c33010697a61bc6f8797789a5491. Repository push activity 2026-12-12T02:19:47Z does not mean master or released binaries changed.

| Capability | Source observation | Readiness limitation |
|---|---|---|
| Native PoDA publication and retrieval | syscoincreatenevmblob, syscoincreaterawnevmblob, getnevmblobdata, listnevmblobdata | Existing implementation, requires appropriate node/wallet; retention finite; no live verification |
| Hash formats | Legacy Keccak and versioned BLAKE2s (33-byte encoded commitment); read RPC accepts 32-byte digest or txid | Do not conflate commitment encoding and lookup key |
| PoDA size | feature_nevm_data.py constructs a maximum 2 MB blob, checks all five nodes recover bytes, rejects oversized blob, tests expiry/restart | Test source only, not locally run; no throughput or price claim |
| Inter-chain SPV | syscoingetspvproof returns transaction/Merkle/header-related proof data | Existence is not proof of a deployed trustless Bitcoin withdrawal mechanism |
| AuxPoW / existing finality | auxpow.cpp and llmq/quorums_chainlocks.cpp in pinned tree | Current network health and hashrate not measured |
| Recoverable publication | PR #632 adds signed prepare and relay RPCs; author reports five-node regtest passed | Open, not merged; no guarantee of release |
| PQ ChainLocks | PR #609 proposes SLH-DSA operator identities and scheduled Merkle-WOTS+ keys; explicitly release-disabled public activation, no production height | Open, not production-ready |
| PoDA retention and cold sync | PR #648 stacked on #609; author reports two local cases passed, full daemon rehearsal pending; native zk proof receipts explicitly not implemented | Open draft |
| Sentry operator changes | PR #647 staged relay-envelope testing; no active call site | Open draft, not relay permission |

## Implications for SYS-GROW
Prefer native DA tooling over generic document anchoring until comparison proves an unmet need. A read-only PoDA availability/retention diagnostic, local synthetic publication recovery harness, or proof-format interoperability tests are candidate engineering tasks. Do not use funds, wallets or public network writes. Treat PQ-specific application plans as conditional on activation, test evidence and release. Do not assume native zk verification or trustless Bitcoin withdrawal is deployed. 

## Research policy proposal
Use latest official release tag, pinned commit, upstream functional tests, recent open/merged PRs, consensus activation gates and independently verified runtime behavior before relying on website descriptions. Record source revision and retrieval date; distinguish code presence, test evidence, release inclusion and live activation. Audit managed EVM and zkSYS separately; exact repository paths remain to be verified (guessed names were not found). No build or live node execution performed here.

## Sources
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/rpc/nevmrpc.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/rpc/wallet/nevmwalletrpc.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/test/functional/feature_nevm_data.py
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/rpc/assetrpc.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/auxpow.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/llmq/quorums_chainlocks.cpp
- https://github.com/syscoin/syscoin/releases/tag/v5.1.3
- https://github.com/syscoin/syscoin/pull/609
- https://github.com/syscoin/syscoin/pull/632
- https://github.com/syscoin/syscoin/pull/648
- https://github.com/syscoin/syscoin/pull/647
