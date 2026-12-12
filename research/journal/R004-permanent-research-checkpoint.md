# R004 permanent research event commitments and merged-mining baseline
2026-12-11 Pacific. ChatGPT via Keyare; no funds, wallets, or network writes.

## Security baseline
Recent search snapshots: SYS 366.2 EH/s Minerstat, 370.04 MiningPoolStats, 396 CoinWarz; BTC 963 CoinWarz Dec 11 12:05 UTC, 1007 Startmining Dec 11. Rough ratio 36.4–41.1%, not exact merged-miner participation. CoinWarz direct open instead returned Dec 6 356 EH/s and describes 60-second target, inconsistent with pinned Core mainnet target 150 seconds (576 expected blocks/day). Treat third-party estimates with caution. Official status-api.syscoin.org/mining unavailable via web retrieval; do not invent pool shares or independently validated hashrate. Rootstock's Q2 2026 report 809.63 EH/s, 83.96% of Bitcoin hashrate, is a different period/metric. Merged mining alone is not unique. AuxPoW commits auxiliary block into parent work; not every Syscoin block is a Bitcoin-confirmed transaction. ChainLocks add separate quorum assumptions.

## Durable research history design
Research event = version, project, event type, task identifier, prior event reference, evidence digest, authorization and signature. Record substantive events (task completion, independently reproduced results, rejected hypothesis, membership delegation/revocation, dispute resolution) only when useful. Never publish secrets, private research or personal data. Canonically serialize and domain-separate leaf and internal-node hashes; specify event count, index, padding convention and version; retain full signed manifests and proof paths in multiple archives. Anchor a batch root through an ordinary eligible transaction commitment, with actual script policy verified in regtest first (Core policy MAX_OP_RETURN_RELAY 83 bytes, not a consensus guarantee). Keep txid, block hash, inclusion proof, and separately validated finality evidence. PoDA is temporary payload distribution; permanent canonical transaction commitment is distinct. Pruned nodes may not serve original blocks, and no chain guarantees preservation if all archives disappear.
Core gettxoutproof builds a CMerkleBlock from stored block; verifytxoutproof checks Merkle root and active-chain inclusion. Neither alone independently establishes ChainLock finality to a remote client. Compare archived proof, local independently validating Core and current canonical state; distinguish timestamp/commitment from scientific truth and exact creation time.

## Arithmetic only
- 1 events: 32 bytes individual digest payload vs 32 bytes batch root; 0 bytes sibling hashes per balanced proof (exclude overhead).
- 10 events: 320 bytes individual digest payload vs 32 bytes batch root; 128 bytes sibling hashes per balanced proof (exclude overhead).
- 100 events: 3200 bytes individual digest payload vs 32 bytes batch root; 224 bytes sibling hashes per balanced proof (exclude overhead).
- 1000 events: 32000 bytes individual digest payload vs 32 bytes batch root; 320 bytes sibling hashes per balanced proof (exclude overhead).
- 10000 events: 320000 bytes individual digest payload vs 32 bytes batch root; 448 bytes sibling hashes per balanced proof (exclude overhead).
Three arithmetic assertions passed in JS. No actual Merkle tree, network or fee measurement. Batching is generic; compare OpenTimestamps, Bitcoin anchoring, signed transparency logs, Rootstock, and Syscoin combined identity + finality + temporary DA. Use archival data retention policy rather than assume permanent access to all bytes.

Next: generate actual Merkle inclusion fixtures and demonstrate recovery from original-repository loss with replicated evidence. Actual Core regtest remains outstanding. Measure proof package size, inclusion/finality latency, verification cost, archive recovery and onboarding vs strongest equivalent controls. Do not manufacture transactions for demand. No concept passes competitive gate yet.

- https://miningpoolstats.stream/syscoin
- https://minerstat.com/coin/sys
- https://www.coinwarz.com/syscoin-hashrate
- https://www.coinwarz.com/bitcoin-hashrate
- https://pro.startmining.io/en/network
- https://status-api.syscoin.org/mining
- https://docs.syscoin.org/docs/guides/mining_setup
- https://docs.syscoin.org/docs/architecture/data-availability
- https://www.rootstocklabs.com/blog/rootstocklabs-institutional-bitcoin-finance-q3-2026/
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/kernel/chainparams.cpp#L175
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/txoutproof.cpp#L22-L175
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/auxpow.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/policy/policy.h#L76
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
