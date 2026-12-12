# R003 extension — execution client and zkSYS source audit
Retrieved 2026-12-11 Pacific. Read-only research; no build or live chain calls.

| Repository | Pinned default head | Latest release observed |
|---|---|---|
| syscoin/go-ethereum | 8b32566e0c4305dcaf07c1753e9f336db4a25d88 (Oct 23) | v5.1.0, July 21 2026 UTC |
| syscoin/zksync-os-server | 58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e (Dec 4 UTC) | v0.24.5, Nov 22 2026 |
| SYS-Labs/rollux | c130eda3e882ad5c7dd8016d9168b33597d305f4 (May 15 2024) | rollux-1.2.6, May 10 2024 |
| syscoin/latticefold | 3854e5f94221a83756865bace50cf31562b1876e (Feb 7 2026) | No latest release retrieved |

## Concrete source findings
- Geth eth/nevm_pair_test.go constructs a paired Core/NEVM block, rejects mismatched replay and disconnect, and checks tip identity. Test code, not locally executed.
- Geth core/vm/contracts_syscoin_btc_checkpoint_test.go tests batched hash-to-index and index-to-hash primitives. Missing lookup returns zero. Not proof of a functioning trustless BTC withdrawal. Liberty release notes specify NEVM activation 975316 and Core cutover 2292816; actual activation and deployed contract identity not independently verified.
- zkSYS staking vault source accounts for deposited native SYS and mirrors stake weight into a registry; withdraw updates weight and transfers native SYS. This is not evidence of production yield or actual deployment.
- zkSYS mainnet plan explicitly draft: NEVM 57, proposed Gateway 57570, zkSYS 5757; SYS native gas asset, settlement through Gateway. Launch requires deployment-specific identities, matching guest and verifier artifacts, isolated genuine-proof rehearsal and operator approval. Nov 17 audit says keep v32 on testnet; Nov 22 release records corrected V2 guest and testnet verifier port. Do not infer production activation.
- Rollux repository age does not establish network status; LatticeFold is research code from metadata only.

## Next engineering priorities
1. Implement local read-only PoDA retrieval validation and retention diagnostics, with synthetic fixture tests and exact RPC shape from Core; compare to existing upstream tools.
2. Compare Bitcoin checkpoint interfaces with ordinary SPV alternatives; verify activation and use case before prototyping. No bridge or funds.
3. Build a capability evidence registry: source revision, release, activation, test and live evidence separate; reject unknown production claims.
4. Review zkSYS integration tests, prover pins and deployment gates; no mainnet-specific application assumptions.
5. Investigate agent-oriented audit receipts only if an unmet requirement relative to existing signed logs or timestamping is demonstrated.

## Sources
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/eth/nevm_pair_test.go
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/core/vm/contracts_syscoin_btc_checkpoint_test.go
- https://github.com/syscoin/go-ethereum/releases/tag/v5.1.0
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-mainnet-deployment-plan.md
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-airbender-os-settlement-2026-11-17.md
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/contracts/src/zksys/ZkSysNativeStakingVault.sol
- https://github.com/syscoin/zksync-os-server/releases/tag/v0.24.5
- https://github.com/SYS-Labs/rollux/tree/c130eda3e882ad5c7dd8016d9168b33597d305f4
- https://github.com/syscoin/latticefold/tree/3854e5f94221a83756865bace50cf31562b1876e
