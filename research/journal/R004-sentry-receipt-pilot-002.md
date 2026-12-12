# R004 Sentry research receipt pilot 002
2026-12-11 Pacific. Executed local Node v22.16.0. No live nodes, wallets, credentials or real research data.

14/14 tests passed using actual Ed25519 signature generation and verification (ephemeral application-only keys, no Sentry keys). Signatures bind project, epoch, fictional snapshot, task, expiry, result digest and signer ID to a domain-separated ordered array. A certificate requires three distinct signer IDs, three distinct supplied owner labels and matching result digest. 64-byte signature. This is a synthetic fixture, not an approved cryptographic protocol.

| Test | Result |
|---|---|
| valid 3-of-4 | Pass |
| alternate valid quorum | Pass |
| insufficient quorum | Pass |
| duplicate signer | Pass |
| tampered result | Pass |
| forged signature | Pass |
| wrong project | Pass |
| wrong task | Pass |
| stale epoch | Pass |
| wrong snapshot | Pass |
| expired | Pass |
| revoked signer | Pass |
| shared owner | Pass |
| conflicting evidence | Pass |

## Important limits
The roster and owner labels are trusted fixture inputs. A public ProTx registration identifies a node, not a unique beneficial owner. Unknown owner relationships cannot be treated as independent. A signature authenticates a statement, not correctness of the scientific result. A verifier cannot safely establish global latest membership from one untrusted node. Expiration relies on the supplied clock. No persistence, real lease generation, actual operator authorization, network, reorg handling or equivocation detection was implemented. Two conflicting fully signed certificates are possible if threshold assumptions fail. Do not deploy this code.

Use an established consensus mechanism, e.g. CometBFT as a comparison, with an explicit validator membership transition protocol rather than inventing consensus. Compare conventional federated membership to opt-in Sentry registration with identical transport/consensus. Need verified snapshot, scoped key binding, revocation recovery and independently evidenced operator ownership. No access to consensus keys. Keep research review independent of coordinator votes and preserve disagreements. Next: compare actual onboarding/recovery steps and local distributed transport using fictitious membership; preserve zero-spend policy. No validated commercial advantage.

- https://www.rfc-editor.org/info/rfc8032/
- https://www.rfc-editor.org/rfc/rfc8785.html
- https://github.com/cometbft/cometbft/blob/main/spec/consensus/consensus.md
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/rpcevo.cpp#L78-L150
