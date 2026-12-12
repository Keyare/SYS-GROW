# R004 distinctive-fit screen: temporary shared data
Retrieved 2026-12-11 Pacific. AI-assisted by ChatGPT, operator Keyare. No live tests or expenditure.

## Source and existing competitor check
Pinned Core transaction.h defines 2,097,152 bytes/blob, 32 blobs/block, 21,600 seconds expiry, 7,200 seconds recent mandatory-data window. nevmconsensus.cpp PruneToBatch compares median-time input against blob metadata expiry; actual finality/clock behavior depends on call sites and release. This is not permanent storage.
SyscoinHub publicly describes a PoDA archive with bounded storage and both Keccak/BLAKE2s integrity checking. Its dashboard displays captured blobs. Not independently verified, but sufficient to require duplication review. Do not prioritize a generic archive/verifier as a differentiated commercial product.

## Arithmetic (not measured performance)
At constant incoming 1 GiB/day, ideal retained raw data = rate x window. Syscoin six hours: 0.25 GiB. Celestia seven-day light-node sampling window: 7 GiB. Ethereum 4096 epochs at 32 x 12-second slots: 18.2044 GiB. This is a 28x and 72.82x difference in nominal window duration, not a claim of lower overall cost or equivalent guarantees. Different roles, replication, erasure coding, archive obligations, consensus and recovery windows matter. Ordinary object storage can also expire bytes after six hours.

## Wildcard use cases and rejection gates
- Independent orchestration of time-limited industrial simulations across mutually distrustful organizations. Require independent data recovery during computation and agreed publication ordering. If signed object storage and replicated logs meet identical requirements more cheaply, reject.
- Temporary synchronization of disaster-response logistics between organizations. Reject public raw personal or location-sensitive data; conventional offline-first/mesh tools may be more effective; chain access may fail during outages.
- Multi-studio rendering task exchange: compare encrypted cloud exchange, signed job records, and distributed DA only if participating studios actually need independent availability. If operator trust is acceptable, conventional storage likely wins.
- Generic PoDA archive: reject as primary prospect absent a distinctive unmet requirement; investigate existing projects rather than duplicate.
- AI-agent coordination: same gate; not a reason for unrestricted agent runtime or funding.

## Preregistered next experiment
Use identical synthetic 1 MiB payloads and a defined 6h recovery SLA, plus separate 7-day archival scenario. Compare conventional replicated signed object storage, Syscoin PoDA, Celestia and Ethereum with explicit trust model. Measure successful independent retrieval, publication-to-retrieval latency, cost per delivered GiB including archives, setup and recovery time; record failure assumptions and missing values. Provisional decision threshold: >=20% total cost reduction or >=30% operator effort reduction at equal stated security/availability requirements, or a demonstrated critical unmet requirement. Threshold is analyst-selected, not market evidence. Stop if no distinct need or comparable advantage. No paid services, wallets or mainnet writes.

Sources:
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/nevmconsensus.cpp#L199-L246
- https://docs.celestia.org/learn/celestia-101/retrievability/
- https://eips.ethereum.org/EIPS/eip-4844
- https://ethereum.org/developers/docs/scaling/optimistic-rollups/
- https://syscoinhub.com/agent6_poda_archive.html
- https://syscoinhub.com/dashboard.html
