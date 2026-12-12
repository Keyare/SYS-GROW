# R004 focused screen — artist-controlled music production
2026-12-11 Pacific. ChatGPT via Keyare. Public research only; no private recordings or personal project data. Focused exception to broad sector rotation; retain rotation.

## Market evidence
Muse Group's April 2026 survey reports 78% open to AI but 82% do not want AI generating their music; UK Music survey reported by Musicians' Union Nov 2025 reports 91% want training consent. Different populations, not comparable measurements; tool-maker/industry survey bias. Nordic survey reported by CISAC: 77% support creator choice over training and 74% support compensation. Deezer/Ipsos Nov 2026 finds 80% support labeling AI music; industry-sponsored public opinion, not willingness to pay. Demand for control and disclosure is more grounded than demand for a specific ledger.

## Competition
- Suno Studio 2.0 support documentation Nov 23: MIDI, automation, effects and custom instruments, but no native VST/AU compatibility. It is not correct to say AI music platforms cannot integrate with existing DAWs. REAPER Composer's Assistant is an existing public repository; source execution not performed.
- Nov 30 Reddit decentralized DAW/VST/opt-in proposal is closely related concept; authorship and implementation not established. One discussion is not demand evidence.
- DDEX RIN captures session contributor metadata; C2PA 2.4 music guidance provides signed manifests for DAWs and distributors. YouTube supports AI usage disclosure through DDEX. Provenance alone is not a distinctive Syscoin advantage. Neither chain nor signed receipt can prove authorship, training consent, or human performance if the source lies.
- Kits artist voice workflow requires artist approval for commercial release; existing licensing service. Audius already offers decentralized music sharing. Neither rights marketplace nor streaming is novel just because it uses tokens.

## Candidate architecture and counterfactuals
Local-first production assistant with artist-owned editable MIDI, stems and plugin state, live vocals preserved, opt-in authorized models, familiar DAW. Rendering stays local or explicit licensed compute; no chain required for music generation. Separate optional cross-provider coordination layer; signed job inputs and consent, privately stored audio, portable receipts, standard DDEX/C2PA export. No raw audio/voice/person identifiers on public chain. Compare strongest conventional signed log, replicated store and federation; compare EVM chains/L2 and decentralized compute products. Syscoin NEVM may provide shared state for mutually distrustful providers; native PoDA can carry short-lived non-sensitive coordination data, but six-hour expiry is not an archive. No on-chain need established for a single musician.

## Hypotheses (unvalidated)
1. Portable consent/license state for independent vocal-model providers, with explicit scope, expiration and revocation for future jobs. Cannot retroactively untrain models or prevent unauthorized inference. Conventional signed credentials and licensing services are controls.
2. Independent production-service network: musician requests arrangement/render/voice processing; competing service operators accept and produce outputs, with artist approval and verifiable job receipts. Shared reservation/completion state may remove dependence on one marketplace operator. Ledger cannot objectively verify audio quality or licensed plugin access. No funds, escrow or deployment.
3. Cross-studio session handoff: temporary PoDA coordination only where independent availability required. Ordinary shared files and DDEX likely win for most.
4. Artist provenance/disclosure: C2PA/DDEX first, optional shared timestamp/status only if demonstrably needed; no claim of bypassing AI detection or guaranteeing distribution.
5. Wildcard: artist-controlled cooperative of independently operated specialist production services, with portable job and license state allowing providers to leave without locking artists' projects. Existing federated registries and compute marketplaces are mandatory controls.

## Next bounded experiment
Synthetic job IDs and manifests only. Compare local signed job records + replicated conventional queue vs simulated shared-state registry for concurrent reservation, consent expiry, provider failure and recovery. Measure duplicate accepted jobs, unauthorized requests, recovery time, operator steps and cost including archive/identity/licensing. Preregister 20% cost or 30% effort improvement at equivalent security and reliability, or critical unmet requirement. These are provisional analyst thresholds. No chain advantage assumed; no wallet, real payment, training, outreach or public audio. Research actual alternative compute marketplaces and live capabilities before any recommendation.
 
## Decision
Music workflow has grounded pain points; best exploratory research target is cross-provider interoperability, not another streaming token or generic provenance ledger. No product passes distinctive-fit gate; no code, runtime or user tests in this screen.

- https://www.mu.se/posts/muse-group-ai-survey
- https://musiciansunion.org.uk/news/uk-music-report-reveals-music-creators-thoughts-on-ai
- https://www.cisac.org/Newsroom/society-news/nordic-digital-music-survey-2026-consumers-demand-control-over-ai-generated
- https://newsroom-deezer.com/2026/11/ai-music-labeling-deezer-ipsos-survey/
- https://help.suno.com/en/articles/13670529
- https://www.reddit.com/r/aiMusic/comments/1y94dt0/white_paper_a_decentralized_multisharded/
- https://github.com/m-malandro/composers-assistant-REAPER
- https://ddex.net/standards/recording-information-notification/
- https://spec.c2pa.org/specifications/specifications/2.4/music/guidance_applying_content_credential_music_assets.html
- https://support.google.com/youtube/answer/17124251?hl=en-333
- https://app.kits.ai/tracks
- https://docs.audius.co/learn/concepts/protocol/
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/params/config.go#L75-L100
