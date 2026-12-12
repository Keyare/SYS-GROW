# R004 — Consumer complaints: anti-impersonation screen
2026-12-12 Pacific; ChatGPT GPT-6.2, operator Keyare. User-directed targeted evidence screen, not a divergent ideation cycle. No live targets, personal contact data, network transactions, Sentry application, spend or outreach.

## Problem evidence
Purposive Reddit search for spam calls, fake websites, sponsored search fraud, counterfeit goods and intrusive ads, retrieved 2026-12-12. Eight threads below were selected for distinct mechanisms; not randomly sampled, no prevalence estimates, no independently verified individual allegations. March 12 and Nov 27 2026 spam-call threads describe repeated calls despite blocking. Oct 31 and Sept 21 2026 search threads describe alleged fake sponsored results; Sept 24 thread describes loss of confidence even when searching for official financial sites. Nov 3 counterfeit thread describes uncertainty shopping online; Sept 4 ads thread describes website instability. An older support-number thread describes a purported fake call center in search. Avoid reproducing any real suspicious URLs, numbers or user handles.
CAFC received over 112,000 fraud reports and C$704m reported losses in 2025 (all fraud categories). FTC June 2026 release reports US$3.5bn impersonation losses for 2025. These are reported losses, not market size, not additive across currencies and not evidence a specific app would prevent them.

## Screen
| Problem | Incumbent | Decision |
|---|---|---|
| Rotating/spoofed caller IDs | CRTC STIR/SHAKEN, carrier filters, call screening | Reject permanent number blacklist; number can be spoofed or reassigned. |
| Fake sites/search ads/support numbers | Google Safe Browsing, PhishTank, OpenPhish, official contact lists, VERIFIED Domains | Explore positive verified contact discovery rather than merely unknown-is-safe negative lists. |
| Email impersonation | DMARC RFC 9989, SPF/DKIM; organizational credentials vLEI/KERI | Domain auth not proof of intent or brand ownership; do not replace standard mail authentication. |
| Counterfeit products | Amazon Transparency serialization, GS1 Digital Link | Physical binding and copied labels remain problems. No chain advantage demonstrated. |
| Ads and website bloat | Local filters, Brave Shields/Rewards | Reject chain for blocking; publisher settlement may be separate but incumbent exists. |
| Cross-channel impersonation | Monzo call status; Android real-time bank app verification; GLEIF vLEI | Existing strong controls; cross-organization discovery is a hypothesis, not proven unmet demand. |

## Exploratory concept: verified contact directory
One independent app/extension opens the official published contact for a claimed organization; checks locally against a signed, versioned public manifest issued by organization keys validated by an accredited issuer. Never accept a caller just because the displayed number matches. Use official callback or authenticated app, and distinguish listed contact, unverified, unavailable and known warning. No promise that a listed site is safe, no public personal numbers/emails or fraud allegations, no crowdsourced permanent blacklist. No token, wallet or blockchain for ordinary users. Revocation, key recovery, appeals, name collisions, compromised issuer/endpoint, freshness, accessible UI and platform integration are primary product risks. Could serve smaller organizations without dedicated app; demand, issuer participation and WTP unmeasured.

Potential Syscoin role only if independent publishers/clients need consistent globally ordered versions without trusting a common log operator: publish batch commitments or data for temporary cross-client recovery. Source implementation allows PoDA data retrieval and tests finite expiry; not permanent data storage or identity verification. A signed CDN plus independent witnesses (RFC 9162 style, Rekor) is strong conventional baseline. Other-chain baseline: Namecoin registry (its FAQ acknowledges phishing persists), generic EVM registry, and Forta (Web3 threat intelligence; not equivalent to general consumer authentication). Compare same issuer trust, freshness, retention, operational resilience, privacy, fees and accessibility. Do not store consumer data or raw reports on chain. Removing Syscoin currently loses no demonstrated benefit.

## Model and results
Hypothesis: adding a hypothetical common canonical-root check to a signed directory has no decision advantage over an equivalent independent witnessed-root check. Before running, require all 12 authored fixture expected decisions to match and compare every witnessed/anchor output; stop after 12. Executed pure JavaScript in tool runtime; code and output recorded. Signature/expiry/consistency are Boolean inputs, not actual cryptographic or network tests. Results: 12/12 fixture outcomes match, 0 differences between witness and hypothetical anchor, 2 differences compared to signed directory alone (conflicting and unavailable root). Compromised authorized site remains listed: critical distinction between endpoint binding and safety. No empirical detection or false-positive rates; no claim about Syscoin runtime. Model equivalence is by construction; it exposes the requirement for evidence that a chain supplies the consistency oracle more efficiently/reliably than witnesses, not a performance result.

## Proposed next gate
Obtain approved, consenting user and organization research; measure actual misdirected contact frequency, completion time, wrong-destination rate, coverage, revocation propagation, false confidence, accessibility and support cost. Pilot threshold proposed: >=90% unaided official-contact completion in 30 seconds, zero critical false-safety interpretations in fixture usability tasks; compare browser bookmarks/official apps and signed witnessed directory first. For blockchain evaluation require independently reproducible material advantage (proposed >=20% lower full lifecycle cost or an evidenced availability/trust requirement that alternatives cannot meet at equivalent cost), p95 revocation visibility <=60s with explicit fail-closed handling, no degradation in safety, privacy or recovery. These are proposed decision thresholds, not measured. Stop chain work if equivalent controls meet them without chain. No user testing until approval.

## Source audit refresh
Core v5.1.3; master de30f6155497c33010697a61bc6f8797789a5491, launch 1b3fbed971ce8ef2e7df536a0ade8cc193a935cc. getnevmblobdata RPC at nevmrpc.cpp:98; functional fixture at feature_nevm_data.py:52–56 asserts five-node retrieval, lines 147–183 exercise mocktime expiry. Launch chainparams.cpp:173,186 configure NEVM 57 and PoDA start 1586000; no live proof. PR 648 still open, recent Core CI 48940806986/48940806917 no conclusion. Geth v5.1.0, launch 6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd config lines 76,92,96 chain 57 and Nexus/Liberty fork heights; PR 48/49 open; recent CI cancelled and success on different heads. zkSYS v0.24.5, launch 493d43f7d12ea7925c373e27d4e7c37b3ac45e44, pinned default V32 deployment plan explicitly draft at line 3, genuine proof rehearsal gate at line 27; open PR 441–445; latest run 48939723702 no conclusion, 48939477373 success on separate head. No upstream tests executed, no new live activation claim. PR #11 remains audit home. Product screening does not advance any capability conditional on launch.

## Sources
- https://www.reddit.com/r/Scams/comments/1rs2dxb/canada_had_it_with_spam_calls/
- https://www.reddit.com/r/ontario/comments/1y7297w/does_anyone_else_get_a_dozen_spam_calls_a_day/
- https://www.reddit.com/r/google/comments/1xk0w6y/scams_in_sponsored_search_results/
- https://www.reddit.com/r/Scams/comments/1wly2x4/usit_finally_happened_to_me_thanks_to_google/
- https://www.reddit.com/r/amazonprime/comments/1xmr5w1/shopping_on_amazon_feels_like_im_going_to_get/
- https://www.reddit.com/r/enshittification/comments/1w76v7s/ads_continuously_crashing_websites/
- https://www.reddit.com/r/Scams/comments/1en9a7w
- https://www.reddit.com/r/Scams/comments/1wpc7ci/us_urls_make_me_itchy_dont_click_it_google_it_or/
- https://centreantifraude-antifraudcentre.ca/features-vedette/2026/02/top-fraud-2025-fraudes-plus-courantes-eng.htm
- https://www.ftc.gov/news-events/news/press-releases/2026/06/ftc-data-show-people-reported-losing-3-point-5-billion-imposter-scams-2025
- https://crtc.gc.ca/eng/archive/2026/2026-52.htm
- https://developers.google.com/safe-browsing/v4/advisory
- https://www.phishtank.org/developer_info.php
- https://www.openphish.com/phishing_feeds.html
- https://datatracker.ietf.org/doc/html/rfc9989
- https://www.gleif.org/en/newsroom/blog/how-the-vlei-uses-keri-to-give-organizations-control-of-their-identity
- https://monzo.com/help/monzo-fraud-category/monzo-call-status-web
- https://support.google.com/android/answer/17080867?hl=en-gb
- https://verified.com/explore/
- https://www.rfc-editor.org/rfc/rfc9162.html
- https://docs.sigstore.dev/logging/overview/
- https://sell.amazon.ca/programs/Transparency
- https://support.gs1.org/support/solutions/articles/43000729075-what-is-gs1-digital-link-
- https://brave.com/brave-rewards/
- https://docs.forta.network/en/latest/scam-detector-bot/
- https://namecoin.github.io/namecoin.org/docs/faq/
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/rpc/nevmrpc.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/test/functional/feature_nevm_data.py
- https://github.com/syscoin/syscoin/blob/1b3fbed971ce8ef2e7df536a0ade8cc193a935cc/src/kernel/chainparams.cpp
- https://github.com/syscoin/go-ethereum/blob/6efc8d3e96fe1db83296e8a9f11e709a7da1d6dd/params/config.go
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-mainnet-deployment-plan.md
