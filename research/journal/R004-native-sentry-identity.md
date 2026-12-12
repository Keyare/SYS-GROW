# Native Syscoin research identity root
2026-12-11 Pacific; requested by Keyare. Source-only audit, 15 synthetic policy checks executed in JS, no actual Syscoin signatures, transactions, wallets or nodes.

## Native mechanism
At Core revision de30f6155497c33010697a61bc6f8797789a5491:
- dmnstate.cpp serializes ownerAddress using WitnessV0KeyHash(keyIDOwner); operator BLS key is distinct.
- util/message.cpp defines the domain "Syscoin Signed Message:\n"; MessageVerify accepts PKHash and WitnessV0KeyHash, base64 decodes, recovers compact pubkey from MessageHash and compares Hash160 with destination. This is a native proof-of-key-control mechanism. It does not support all script types.
- wallet/rpc/signmessage.cpp delegates to wallet SignMessage with decoded destination. Exact wallet type support and owner-address roundtrip remain to be verified on isolated regtest; no native signatures executed.
- providertx.cpp checks external collateral unspent and required amount; deterministicmns.cpp rejects duplicate collateral, owner key and valid operator key across registrations. Different keys and collateral outputs can still belong to the same person.
- protx_list allows active valid registration at specified height. Verify canonical chain state from a trusted/local validating source, not a single untrusted RPC. Recheck freshness and revocation. A valid registration is not consent or proof of real-world independence.

## Revised architecture
Syscoin-native owner proof is the trust root for participating Sentry coordinator admission. A human-approved, expiring project-scoped delegation signed using the registered owner address authorizes an application-only key (e.g. Ed25519). No BLS consensus key export/reuse; no need for the owner to sign each task; no spending. Challenge binds network/genesis, project, purpose, ProTx, owner address, application key, nonce, expiry; include version, canonical encoding, snapshot policy and revocation mechanism before implementation. Verify native signature against registered owner, valid current registration and collateral; fail closed on stale/unavailable state. Existing registration alone cannot authenticate arbitrary API clients. Need reviewed nonce consumption and rotation protocol, not merely nonce equality. This is a proposal; no live enrollment.

## Synthetic admission policy checks
- valid fixture: PASS
- invalid registration: PASS
- spent collateral: PASS
- owner changed: PASS
- native signature false: PASS
- wrong genesis: PASS
- wrong network: PASS
- wrong project: PASS
- wrong purpose: PASS
- wrong service key: PASS
- expired: PASS
- stale snapshot: PASS
- revoked: PASS
- wrong nonce: PASS
- wrong node: PASS
Signature verification, unspent status, snapshot freshness and revocation are fixture booleans, not measured chain evidence. This is a policy gate specification only, no cryptographic verification implemented in this script. Next: isolated regtest native signmessage/verifymessage owner witness address roundtrip, reject tampered scope and replay, verify registration and owner-change handling; compare ordinary signed roster and other chains.

## Economic relevance
Off-chain message signatures generate zero required on-chain transactions. Existing collateral is not incremental demand; count only genuinely additional participants with independent service need. Measure customers, paid service revenue, retention, actual required on-chain fee expenditure and incremental registration/collateral net of exits. A job may use no chain writes; optional settlement or attestations must solve an actual customer requirement and pass distinctive fit. Fee use = genuine jobs x necessary transactions per job x actual fee per transaction. No prices forecast, purchases, artificial activity, or assumption of net token demand; service value and token price are not equivalent. No new transaction merely for fee generation.

## Decision
Native root of trust is a plausible Syscoin-specific onboarding advantage, not established relative to competing registries. Preserve off-chain low-cost operation and ordinary user interface. Human authorization required before real enrollment or expenditure.

- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/evo/dmnstate.cpp#L36-L57
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/util/message.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/wallet/rpc/signmessage.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/wallet/wallet.cpp#L2218-L2229
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/evo/providertx.cpp#L176-L241
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/evo/deterministicmns.cpp#L567-L589
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/rpcevo.cpp#L101-L150
