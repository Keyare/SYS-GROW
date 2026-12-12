# R004 music production coordination: first comparative screen
2026-12-11 Pacific; ChatGPT via Keyare. No private audio, wallets, deployment or spending.

## Existing solutions
AudioGridder hosts VST2/VST3/AU plugins on network servers; ReaMesh provides peer-to-peer REAPER collaboration (GPL-3.0 repository, metadata push Dec 10 UTC). REAPER's native ReaScript API exposes stem and mix render settings. Audiomovers supports remote audio collaboration. Akash already offers a decentralized compute marketplace. These are existing alternatives, not proof of quality, security or revenue. Do not duplicate them without evidence.

## Audio transport screen
Core source defines 2 MiB/blob, 32 blobs/block and 6h expiry. Synthetic 240-second stereo PCM at 48kHz/24-bit:
| Stems | MiB | Minimum blobs (aggregate packing) | Minimum full-block capacity units rounded up | Ideal seconds at 20 Mbps upload |
|---:|---:|---:|---:|---:|
| 1 | 65.92 | 33 | 2 | 27.6 |
| 8 | 527.34 | 264 | 9 | 221.2 |
| 24 | 1582.03 | 792 | 25 | 663.6 |
| 48 | 3164.06 | 1583 | 50 | 1327.1 |
No actual upload; no throughput claim. Payload should remain in artist-controlled private/local storage; short-lived public DA cannot replace secure long-term session storage. Even encrypted public payloads may expose metadata and be retained by third parties. Avoid putting raw media, voice, license terms or personal identifiers on chain.

## State-machine experiment
Compare ideal serialized transactional queue and ideal serialized shared registry with identical state rules. Test reservation, conflict rejection, lease recovery, stale completion, duplicate completion, post-completion reservation and expiry. Both roles passed 11/11 in JS equivalent logic. No SQL, replication, chain or actual consensus executed; this is a behavioral specification and negative result, not a performance benchmark. Node reproduction script included. A shared chain is not needed for these properties if a trusted coordinator exists.

## Distinctive-fit next gate
Find a real workflow where independent production vendors cannot rely on a single coordinator and require publicly verifiable neutral job/authorization state. Compare signed receipts and replicated transactional queue, federated provider network and Akash/other EVM infrastructure with equivalent trust. Evaluate provider identity, cancellation, privacy, plugin EULA, model consent, quality adjudication and actual end-to-end cost. A ledger cannot objectively judge vocal realism or audio quality. Keep AI production software local-first regardless of outcome; no mandatory token ownership. Candidate wildcard: portability of artist-authorized model-use state between competing vendors without one vendor controlling access; conventional signed credentials and revocation registries are strong controls.

No concept passes distinctive fit. Continue industry rotation alongside this focused track.

- https://audiogridder.com/server/
- https://github.com/ReaMesh/ReaMesh
- https://www.reaper.fm/sdk/reascript/reascripthelp.html
- https://akash.network/docs/getting-started/core-concepts/
- https://www.audiomovers.com/
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
