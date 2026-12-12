# R004 — Sentry infrastructure and independent compute fit
2026-12-11 Pacific. ChatGPT via Keyare. No wallets, node access, payments or deployment.

## Current implementation versus future research
- Core master de30f6155497c33010697a61bc6f8797789a5491 exposes protx_capabilities, a wallet-independent signing-rules and tip identity RPC. Fields include collateral, service payload version, network and next height; PQ flags are explicitly false and activation/preparation heights null in this source. No spare capacity, GPU, job admission, execution or metering fields.
- Functional test rpc_protx_capabilities.py validates response coherence and regtest collateral changes; not executed in this iteration.
- Official installer README currently lists 2 CPU cores (4 preferred), 4 GB RAM (8 preferred), 80 GB storage (100 GB+ SSD preferred), Ubuntu 24.04 minimum. No GPU requirement. Guide states 100,000 SYS collateral. Actual spare capacity cannot be inferred from minima or number of registered nodes.
- PR #647 head 464f540e80b439976328deb9f4ddc02f747b7e9c is draft with no active relay call site; #642 head aa24d95b6e0c8c559c60e35b57da847be8b1b2bb is draft operator wire qualification without live decoder selection; #639 head ed5846174598cf6360aabdadf26547a4227cc716 stages stateless signer with no runtime Sentry path. These are signature and protocol changes, not deployed external compute services.
- Akash documents GPU, CPU and memory provider attributes and leases. Golem documents CPU provider agents and virtualization. Generic decentralized compute is already a competitive market.

## Conditional economics — not actual market or node measurements
Assume 730 hours per month, continuous demand for hypothetical spare core-equivalents and $5 USD/mo incremental expense. Break-even before support, bandwidth, hardware depreciation, failures, margin and idle time:
| Assumed sellable core-equivalent | Ideal monthly core-hours | Illustrative USD/core-hour |
|---:|---:|---:|
| 0.1 | 73 | 0.0685 |
| 0.25 | 182.5 | 0.0274 |
| 0.5 | 365 | 0.0137 |
| 1 | 730 | 0.0068 |
Two arithmetic assertions checked in JS. Do not treat spare capacity as guaranteed, aggregate this across actual nodes, or infer profitability from hypothetical costs.

## New candidate and negative result
Generic GPU AI marketplace rejected as a current Syscoin differentiator: no GPU resource guarantee, scheduler or service metering identified and strong existing alternatives. Optional lightweight independent public-data validation or uptime observation may exploit existing registered operator identities, if operators voluntarily enroll through separate service keys, consensus isolation and explicit workload limits. Examples: independent monitoring of critical public software endpoints, retrieval checks, public scientific result reproducibility. Do not claim collateral proves honesty or that any existing node owes service. Public proof of registration may reduce onboarding only if customers actually require an independently maintained operator registry and if competing identity/reputation systems are weaker or costlier. No current advantage demonstrated.

Next test: compare standalone provider enrollment and separately scoped signed service identity against ordinary PKI, federated registries, Akash/Golem provider selection. Measure steps, failure/revocation recovery, resource isolation and full cost. Verify real willingness to participate before any pilot; no contact or installation without approval. Keep AI music local-first and use existing compute alternatives as controls. No claim that a masternode finances or runs AI research.

- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/rpcevo.cpp#L25-L75
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/test/functional/rpc_protx_capabilities.py
- https://github.com/syscoin/Masternode-Install-Script/blob/master/README.md
- https://github.com/syscoin/syscoin/pull/647
- https://github.com/syscoin/syscoin/pull/642
- https://github.com/syscoin/syscoin/pull/639
- https://akash.network/docs/providers/getting-started/hardware-requirements/
- https://docs.golem.network/docs/golem/overview/provider
- https://akash.network/docs/learn/core-concepts/providers-leases/
