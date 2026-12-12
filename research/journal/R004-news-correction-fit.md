# R004 — News evidence and correction propagation
2026-12-12 Pacific; GPT-6.2 via Keyare. Targeted evidence screen, not ideation cycle. Existing archive-completeness and DA models reviewed; distinct experiment is correction delivery to intermittently connected downstream consumers. No Sentry applications, live media, outreach, or network writes.

## Problem and prior art
Reuters Institute 2026 report (almost 100,000 YouGov respondents across 48 markets) reports rising misinformation concern and historically low trust; survey attitudes do not establish demand for this product. Purposive Reddit threads Sep 16, Oct 12/15, Nov 12 2026 describe difficulty distinguishing AI media, including false accusations against genuine media. Not representative or verified incident records. C2PA signs provenance, not factual truth; missing credentials cannot imply falsehood. Durable credentials already use fingerprint/watermark recovery of manifests. Reuters/Canon/Starling completed a 2023 photo provenance pilot with public blockchain registrations and Filecoin/Storj archives; Starling describes Hedera and NEAR work. NewsDiffs and GDELT already track revisions; GDELT revisits at 24 hours and one week. RJI describes limits of snapshots and classifying corrections. ClaimReview and Fact Check Explorer already distribute fact-check evidence. OpenTimestamps anchors hashes to Bitcoin. No evidence that a new chain alone improves any of these.

## Exploratory product
A neutral evidence viewer for a news link or media asset: show source, exact verified revision, publisher-signed corrections/retractions, independent captures, dates, disputed claims and evidence links. Do not score political opinions, rank outlets ideologically, certify truth, or treat absent credentials as false. A signed lie remains a lie; edited text may be a legitimate correction; authentic images can be miscaptioned. Do not publish private sources, locations, raw evidence or personal data on a permanent ledger. Support redaction, key compromise/revocation, correction and appeal; no permanent blacklist or token requirement. Source consent and rights are mandatory. Scope hypothetical; no actual publishers enrolled.

## Specific hypothesis and benchmark
Could a shared publication layer keep correction notices available to independent syndicators after origin failure? Strong baseline: signed feed with independent mirrors, append-only witnessed log, durable archive and optional Bitcoin timestamp. Compare to same service plus Syscoin PoDA, and existing Hedera/NEAR and Ethereum/C2PA approaches. No need for a chain if mirrored feed satisfies cost, freshness, availability, censorship resistance, privacy and recovery requirements. Permanent commitment does not supply missing correction bytes or reveal omissions. Native PoDA may temporarily make bytes independently retrievable, but has finite retention; archives remain required. If Syscoin removed today, no established user benefit is lost.

## Bounded model
Predeclared metric: number of three synthetic publication notices recovered per client, correction delay; compare six-hour nominal retention to 24h, 7d, 30d with otherwise identical ideal delivery. Stop after four clients x four retention windows and seven assertions. Exact minute model, instantaneous publication, zero packet loss, no chain confirmation or storage costs. Original minute 0, correction minute 30, retraction minute 120; readers offline 0, 8h, 48h, 7d. Expiry modeled inclusive; real Core uses median time and pruning, not exact wall time. Executed JS, 7/7 assertions. Six-hour window: recovery 3/3, 1/3, 0/3, 0/3 (4/12 total); 24h: 6/12; 7d and 30d: 12/12 each, under modeled boundary. Signed feed with same retention has identical results by construction; no measured Syscoin advantage. This is a stress scenario, not actual user distribution. Longer outages and archive failures remain possible. A 7d service requires a durable independent archive; a commitment is insufficient.

## Proposed gate
Measure frequency of corrections not reaching syndicators, p95 time to visible correction, stale displays, offline recovery and comprehension with consenting participants only after approval. Proposed >=95% delivery within 60 minutes to online subscribers, >=99% recovery after 7-day disconnect with defined archive survival, zero incorrect truth badges in controlled tasks, and >=20% full lifecycle cost reduction or concrete unmet independent availability requirement versus strongest equivalent baseline. Thresholds analyst-selected, not measured. Do not promote until real need and comparative advantage independently reproduced. Explore open standardized correction feed regardless of blockchain; test publisher incentives, integration/support burden and cost.

## Upstream refresh
Core latest v5.1.3; master source de30f6155497c33010697a61bc6f8797789a5491 transaction.h:69–74 2MiB/blob, 32/block, 21600-second expiry; nevmconsensus.cpp:199–246 uses median time for pruning; fixture retrieves bytes across five nodes, not executed this iteration. Launch 1b3fbed971ce8ef2e7df536a0ade8cc193a935cc chainparams.cpp:186 PoDA start 1586000 configured, not live verified. Core PR648 open; latest CI 48940806986/48940806917 no conclusion. Geth v5.1.0 launch 6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd config:76,96 chain57/Liberty975316; PR48/49 open; CI 43498275712 cancelled, 43300296131 success different head. zkSYS v0.24.5 launch 493d43f7d12ea7925c373e27d4e7c37b3ac45e44; pinned V32 plan 58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e draft and genuine proof gate; PR441–445 open; CI 48939723702 no conclusion, 48939477373 success different head. No upstream execution or live evidence. PR11 remains audit home. No readiness promotion.

## Sources (retrieved 2026-12-12)
- https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary
- https://ora.ox.ac.uk/objects/uuid%3Abdec3e82-9aee-4301-9556-9d908881c74a
- https://www.reddit.com/r/AskMenOver30/comments/1whm8rg/my_middleaged_male_friends_cant_distinguish/
- https://www.reddit.com/r/mildlyinfuriating/comments/1xu3ich/the_fact_that_we_are_slowly_losing_the_ability_to/
- https://www.reddit.com/r/artificialintelligenc/comments/1x4cfuv/ive_long_wondered_when_we_will_get_to_a_point/
- https://www.reddit.com/r/InstagramEmpire/comments/1x6mq8u/do_you_ever_realize_a_reel_is_ai_only_after/
- https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html
- https://c2pa.org/faqs/
- https://www.thomsonreuters.com/en/press-releases/2023/august/reuters-new-proof-of-concept-employs-authentication-system-to-securely-capture-store-and-verify-photographs
- https://reutersagency.com/authenticity-poc
- https://www.starlinglab.org/?status=in-development
- https://newsdiffs.org/about/
- https://gdeltproject.org/data.html
- https://rjionline.org/research/memory-holes-and-permanent-errors-part-3/
- https://newsinitiative.withgoogle.com/resources/trainings/fact-check-explorer/
- https://opentimestamps.org/
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/nevmconsensus.cpp#L199-L246
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/test/functional/feature_nevm_data.py
- https://github.com/syscoin/syscoin/blob/1b3fbed971ce8ef2e7df536a0ade8cc193a935cc/src/kernel/chainparams.cpp
- https://github.com/syscoin/go-ethereum/blob/6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd/params/config.go
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-mainnet-deployment-plan.md
