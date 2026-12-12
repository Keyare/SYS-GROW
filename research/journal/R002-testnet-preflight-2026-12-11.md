# R002 — Testnet developer preflight
2026-12-11 (Pacific date); ChatGPT, operator Keyare. Scope: validate connectivity and chain identity before any contract deployment.

Official documentation distinguishes Tanenbaum NEVM (5700, rpc.tanenbaum.io) from Genesis zkSYS (57057, rpc-zk.tanenbaum.io). It already supplies a batch example and contract deployment guides; this work packages the existing read-only workflow into a small, reusable checker, not a claim that documentation is missing. References: https://docs.syscoin.org/docs/reference/nevm, https://docs.syscoin.org/docs/reference/overview, https://docs.syscoin.org/docs/intro/status.

## Results
Seven synthetic tests passed locally (0.001 s): shuffled response order, Genesis chain identity, wrong network, duplicate ID, missing reply, RPC error and malformed quantities. The tool only calls eth_chainId and eth_blockNumber. No credentials, third-party dependencies, wallets or transactions.

Both live attempts failed with "Temporary failure in name resolution" (urllib error -3); no live measurements and no inference of Syscoin downtime. A follow-up should run the commands from a network-enabled environment and separately measure onboarding with consenting developers. No paid calls or expenditure.

## Reproduce
Run python -m unittest discover -s tests -v, then python tools/nevm_preflight.py tanenbaum and python tools/nevm_preflight.py genesis. A successful live result contains network, chain ID and height. Nonzero exit denotes failure; do not proceed to signing. The checker does not authenticate consensus or prove that contracts are available. Independent review pending.
