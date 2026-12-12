# R004 — Portable voice-model authorization
Date: 2026-12-11 Pacific. ChatGPT via Keyare. Synthetic research only.

## Human problem and existing products
Council of Music Makers September 2026 guidance identifies distinct permission for training, output use, individual works and contributors. Musicians' Union December 2026 guidance addresses unauthorized replicas. ElevenLabs and Voice-Swap already provide licensed voice workflows; Story offers programmable IP licensing. These are evidence of rights-management needs and competition, not willingness to buy our service.
W3C Bitstring Status List 1.0 already supports portable credential suspension/revocation using signed, compressible status information. A blockchain is not required for this. Use standards rather than replace them. Off-chain licenses and provider obligations remain necessary; a registry cannot establish ownership, untrain a model or revoke prior lawful outputs retroactively.

## Synthetic cache screen
One credential; initial valid snapshot at t=0, revoked t=1. Requests every second through t=600. Refresh once TTL expires if issuer reachable, fail closed otherwise. All requests after revocation. Results:
| TTL seconds | Issuer unavailable until second | Stale accepts | Stale denials | Revoked denials |
|---:|---:|---:|---:|---:|
| 5 | 0 | 4 | 0 | 596 |
| 5 | 120 | 4 | 115 | 481 |
| 30 | 0 | 29 | 0 | 571 |
| 30 | 120 | 29 | 90 | 481 |
| 60 | 0 | 59 | 0 | 541 |
| 60 | 120 | 59 | 60 | 481 |
| 300 | 0 | 299 | 0 | 301 |
| 300 | 120 | 299 | 0 | 301 |
Five arithmetic/logic checks passed in JS. Not actual W3C implementation, blockchain or performance measurement. Denials do not represent denied legitimate users in this scenario. Next test separate valid credential during outage and signed snapshot rollback/equivocation with multiple providers. Include mirrored signed lists, short-lived credentials and independent timestamping as baselines.

## Syscoin counterfactual
NEVM shared state might offer common ordering and independently readable authorization status across competing providers; a conventional signed registry also works if issuers are trusted and reachable. Syscoin cannot enforce compliance in a provider that bypasses authorization checks or determine whether someone legally owns a voice. Privacy and deletion are important; no personal data, actual voices, license text or linkable identifiers on public chain. Even hashes can be linkable. Any PQ-specific claim remains conditional on actual activation, not open PR #609. No verified unique advantage yet. A stronger case would require documented cross-provider issuer failure or equivocation, equivalent trust and recovery requirements, and measured lifecycle cost and usability advantage. Do not pitch a token or mandatory wallet to musicians.

## Decision
Explore interoperable permissions with W3C as baseline; reject generic on-chain consent registry as distinctive product absent proof. Next ideation iteration should cover underrepresented industries. No expenditure or deployment.
- https://www.w3.org/TR/2025/REC-vc-bitstring-status-list-20250515/
- https://councilmusicmakers.org/aiguidance-sep2026/
- https://musiciansunion.org.uk/legal-money/ai-guidance-for-musicians/protecting-yourself-and-your-creative-work
- https://elevenlabs.io/iconic-marketplace
- https://www.voice-swap.ai/business-terms
- https://portal.story.foundation/
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/params/config.go#L75-L100
- https://github.com/syscoin/syscoin/pull/609
