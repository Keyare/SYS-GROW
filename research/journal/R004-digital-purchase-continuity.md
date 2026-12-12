# R004 — Digital purchase continuity and PQ ownership
2026-12-12 Pacific. GPT-6.2 via Keyare. Targeted consumer evidence screen, NAICS 51 information and cultural industries, not ideation cycle. No real purchases, license handling, DRM circumvention, wallets, Sentry application or outreach.

## Human problem
Reuters March 31 2026 reports French consumer group lawsuit regarding The Crew shutdown and over 1.3 million citizens' initiative signatures. Allegations are not judicial findings; signature count measures engagement, not WTP for this service. Two Reddit posts (Jan and Sep 2026) describe apparently lost movie purchases; these are selected anecdotes, not verified incidents or prevalence. Other users may retain access after delisting. Do not conflate licensed access with IP ownership.

## Strong alternatives and counterexample
GOG offline installers and preservation program supply usable copies without recurring vendor authorization. Movies Anywhere already synchronizes eligible movies across retailers but terms require login every 90 days for its offline playback and territorial eligibility. Ultra documents blockchain game ownership and resale; Ubisoft Web3 terms explicitly distinguish ownership of a token from continuing use in a discontinued game. Therefore immutable receipt alone is insufficient. A signed license plus legally distributable offline executable, redundant user-controlled backups and a vendor-approved end-of-life plan is the strongest conventional starting point. For audio plug-ins or sample libraries, portable authorized offline installers and license export may help, but no direct evidence from those buyers collected here.

## Candidate
Vendor-agnostic perpetual-license receipt export with a signed rights manifest, portable installer/archive references, explicit offline execution terms and an approved vendor exit procedure. Only when multiple independent marketplaces must recognize exclusive transferable rights and cannot trust a common authority does an independently agreed current-owner state become a plausible blockchain requirement. No token purchase or wallet burden for ordinary customers; recovery and privacy must be addressed. Never imply a token overrides license terms, copyright, consumer law or lost executables. No resale without explicit legal/contractual permission. No private customer data on public chain. No vendor participation established.

## PQ comparative screen
Canada's Cyber Centre government migration roadmap targets high priority systems by 2031 and remaining systems by 2035; this is a security migration requirement, not demand for blockchain licenses. NIST FIPS 204/205 signatures can authenticate records without a chain. RFC 4998 evidence records renew archive timestamps as algorithms weaken. QRL already uses stateful XMSS with default 1024 OTS slots; one-time indexes require safe management. Algorand reports native Falcon-1024 accounts live Aug 2026, supported by v5.0.0 release announcement; full consensus PQ status distinct, not independently executed here. Syscoin does not have a verified first-mover advantage in PQ accounts. Native UTXO single-spend semantics plus future PQ authorization and merge-mined security might be useful for exclusive transferable claims, but competing chains and signed federated clearing registries must be compared. Ordinary payment support does not imply a native arbitrary asset/license binding. No production application readiness or cost advantage established.

## Source readiness
Core v5.1.3 latest, master de30f6155497c33010697a61bc6f8797789a5491. Launch 1b3fbed971ce8ef2e7df536a0ade8cc193a935cc params.h:110,121 defaults max-int PQ activation/preparation. doc/shrincs-payments.md explicitly disabled release profile, no ordinary Core wallet SHRINCS generation in described change. Note document may lag schedule composition: #634 derives opt-in effective height from preparation, but no public activation assigned. signer.rs:8,24 shows 48-byte public key and 5777-byte output bound for experimental owner signer; this is not user payment readiness or FIPS certification. #635 journal is owner-specific and explicitly excludes arbitrary journal rollback/cloning; do not generalize it to all payment keys. PRs 633–635 open; latest Core runs 48940806986/48940806917 no conclusion. Geth v5.1.0 launch 6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd; PR42/48/49 open; 43498275712 cancelled, 43300296131 success different head. zkSYS v0.24.5 launch 493d43f7d12ea7925c373e27d4e7c37b3ac45e44, PR441–445 open; 48955598099 no conclusion, 48939723702 cancelled. See PR11 source call sites and fixture audit; no new binary or live verification. Avoid reliance on inactive features.

## Bounded synthetic model
Hypothesis: under equal rights and offline executable availability, merely adding a chain receipt does not improve offline use. Before running define seven fixtures and seven assertions; stop after results. Executed JS: 7/7 checks passed. Both offline signed and hypothetical chain portable models succeed in three scenarios (normal, vendor offline with installer, store purchase record missing), and original-owner use in nontransferable-license case; both fail when installer, offline execution or receipt is unavailable. Transfer authorization independent. This is a logical prerequisite matrix, not a DRM bypass, implementation, empirical reliability or blockchain benchmark; equivalence by construction. A chain could differ for exclusive transfers or independent proof recovery, not captured here.

## Next gate
Interview consenting purchasers/vendors only after approval; quantify frequency and financial impact of lost access, recovery completion and time, legally transferable licenses, vendor willingness to distribute offline fallback, user willingness to adopt/pay, archive support and integration costs. Proposed >=90% unaided recovery in <=5 minutes on synthetic legacy package and zero mistaken claim of IP ownership. If offline signed packages achieve the requirement, stop chain integration. Only where exclusive cross-market transfer or independently governed revocation is demanded, measure equivalent finality/availability/security/privacy/retention and lifecycle cost against conventional clearing, Algorand, QRL, existing license chains and Syscoin conditional capability. Proposed >=20% cost reduction or critical unmet requirement; no recommendation without independent evidence. Preserve offline continuity as valuable technology-neutral product candidate.

## Sources
- https://www.reuters.com/technology/french-consumer-group-sues-ubisoft-over-shutdown-online-game-the-crew-2026-03-31/
- https://www.reddit.com/r/extremelyinfuriating/comments/1qk5arg/1500_worth_of_digital_movies_just_disappeared/
- https://www.reddit.com/r/PhysicalMediaMatters/comments/1w7cyh1/this_is_one_reason_physical_media_matters/
- https://www.gog.com/en/about_gog
- https://www.gog.com/news/welcome_to_the_gog_preservation_program_making_games_live_forever
- https://moviesanywhere.com/terms-of-use
- https://developers.ultra.io/game-developers/game-dev-center/
- https://www.ubisoft.com/legal/documents/ubisoftweb3terms/en-INTL
- https://www.cyber.gc.ca/en/guidance/roadmap-migration-post-quantum-cryptography-government-canada-itsm40001
- https://csrc.nist.gov/Projects/digital-signatures
- https://datatracker.ietf.org/doc/rfc4998/
- https://docs.theqrl.org/build/fundamentals/ots-keys/
- https://algorand.co/blog/algorand-v5-0-0-has-arrived-heres-how-to-upgrade
- https://algorand.co/blog/post-quantum-security-frequently-asked-questions
- https://github.com/syscoin/syscoin/blob/1b3fbed971ce8ef2e7df536a0ade8cc193a935cc/src/consensus/params.h
- https://github.com/syscoin/syscoin/blob/1b3fbed971ce8ef2e7df536a0ade8cc193a935cc/doc/shrincs-payments.md
- https://github.com/syscoin/syscoin/blob/1b3fbed971ce8ef2e7df536a0ade8cc193a935cc/contrib/devtools/shrincs-owner-wallet/signer.rs
- https://github.com/syscoin/syscoin/pull/633
- https://github.com/syscoin/syscoin/pull/634
- https://github.com/syscoin/syscoin/pull/635
- https://github.com/Keyare/SYS-GROW/pull/11
