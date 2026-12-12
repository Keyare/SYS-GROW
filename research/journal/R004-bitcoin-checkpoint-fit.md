# R004 — Bitcoin-aware application distinctive-fit screen
Date: 2026-12-11 Pacific; ChatGPT via Keyare. Source revision 8b32566e0c4305dcaf07c1753e9f336db4a25d88.

## Actual implementation
Nexus precompiles 0x64 (hash -> checkpoint index), 0x65 (latest index), 0x66 (index -> hash) are selected by IsNexus. Mainnet Nexus configured at 692846. Batch maximum 100; 4500 base + 1000/item. Last-index lookup 5500. Missing callback or value may produce zero; never interpret zero as valid inclusion. Checkpoint index is not Bitcoin height or confirmation count. No live verification.

## Arithmetic
100 lookups: 104500 gas batched, 550000 separately; 81% less precompile gas only. Does not include external call, calldata, transaction base, contract verification, relay maintenance, actual prices or security differences. Four deterministic arithmetic checks executed in JS tool. See JSON and node script.

## Competitive counterfactual
BTC Relay historically needed separate header submissions and was abandoned after relayer economics failed (Threshold account); modern Atomiq advertises on-chain Bitcoin light clients on several networks. Native checkpoint lookup may reduce duplicated relay logic, but the alternative can offer a different security guarantee. Ordinary Bitcoin nodes/APIs may be cheaper if independent on-chain execution is unnecessary. Native checkpoint membership is not transaction inclusion, accumulated-work verification, custody, or bridge availability.

## Concepts (speculative; no customer evidence)
- Multi-company contract deadline engine triggered by externally agreed Bitcoin checkpoints: avoids a single scheduling authority only if parties truly require on-chain adjudication. Compare signed time feeds and threshold oracles. Weak demand assumption.
- Independent Bitcoin receipt verification integrated into accounting or business settlement: only useful if customer already needs Bitcoin-native settlement and cross-party on-chain verification; ordinary invoice software likely wins otherwise.
- Cross-platform proof validation service: check whether users need both EVM execution and Bitcoin checkpoint evidence; compare modern relay and locally validated Bitcoin node. Do not fund or deploy a bridge.
- Research wildcard: transparent selection of independent test datasets using future checkpoints. Block producers can bias outcomes; reject randomness/security claims without rigorous threat model. Ordinary public randomness beacons are strong alternatives.

## Next gate
Measure live read-only checkpoint availability and exact mapping, age and provenance, examine Core consensus and propagation, compare same trust/finality and actual full lifecycle cost against Atomiq-style light client and ordinary node API. Preregister 20% cost or 30% effort reduction or critical unmet requirement. No product passes yet; do not prioritize another generic crypto payment app. Rotate to non-financial sectors on next ideation cycle.

- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/core/vm/contracts.go#L1255-L1359
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/core/vm/contracts.go#L157-L178
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/params/protocol_params.go#L174-L178
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/params/config.go#L75-L100
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/core/evm.go#L154-L181
- https://docs.atomiq.exchange/overview/core-primitives/bitcoin-light-client/
- https://www.threshold.network/blog/simplified-payment-verification-spv
- https://github.com/ethereum/btcrelay
