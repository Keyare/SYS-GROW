# R004 — Repair funding and infrastructure continuity
2026-12-12 Pacific. GPT-6.2 via Keyare. User-directed targeted complaint screen, not a divergent ideation cycle. Four distinct concepts; no real money, hardware, outreach, private data, deployment or Sentry applications.

## Repair funding
Open Repair Alliance 2024 report: 4676 instances (25% of recorded repair barriers) unavailable parts, 3362 (18%) too expensive. Not population-wide failure rate. Reddit BuyItForLife discussion asks about repairability; r/fixit maker seeks discontinued-part requests, supply-side anecdote not demand count. EU repair directive has product-specific obligations and conditions around lawful/safe compatible and 3D-printed parts. Do not generalize legal coverage. Clutch already offers pooled accepted-design bounties, permissive licenses and royalties for car parts; OpenSpare and Common Parts provide open design infrastructure; ReplacementParts.app and 3D Print Bounty provide fabrication markets. No evidence of their scale or profitability.

Speculative narrower gap: independent repair sites, repair cafes and fabrication marketplaces syndicate the same public request ID, pool commitments without duplicate funding, share rights-cleared accepted design files, and let customers choose a local fabricator. Non-safety-critical knobs, covers or handles initially; exclude electrical, pressure, structural and automotive safety-critical parts, respect IP and material qualification. A common escrow or federation and standard catalog can do this. Only if unrelated operators need neutral independently executed funding/refund state would NEVM or Rollux settlement merit comparison; no automatic proof of physical fit or delivery. PoDA may distribute public signed catalog batches, not long-term design storage. No distinctive advantage established. Retain conditional concept, reject direct marketplace clone.

Arithmetic hypothesis: pooling fixed design cost could materially lower per-owner expense, irrespective of ledger. Assume CAD180 design and CAD12 manufacturing per unit, five group sizes, 20% savings illustrative threshold; five assertions executed. Six owners cost CAD42 each versus CAD192 alone, before verification, shipping, taxes, refunds and coordination. At six owners the illustrative headroom for additional per-owner cost while remaining 20% cheaper is CAD111.60. This is not a quote or market measurement, and conventional pooled funding produces identical arithmetic. Stop after five group sizes. Next gate: independently evidenced overlapping requests across separate marketplaces, rights and safety compliance, design acceptance, time-to-funding and completion, net delivered price and full lifecycle cost, compare ordinary syndication/escrow with EVM alternatives. Require documented demand and >=20% cost or >=30% effort improvement or a critical unmet requirement vs equivalent baseline; thresholds analyst-selected. No human trials or payments without approval.

## Other candidates
- Smart-home continuity: cloud shutdown and subscription complaints; Open Home Foundation October 2026 position paper calls for local-first operation. Matter and Home Assistant already support local control. Reject chain-dependent control; firmware access and authorized maintenance not solved by a ledger.
- Reciprocal encrypted backup: Reddit homelab users seek offsite peer backup and recall discontinued CrashPlan function. Relica, HexOS buddy backups already serve trusted peers, Sia has proof-backed storage contracts. PoDA expires; no permanent storage advantage. Reject generic backup clone; consider only separately evidenced cross-provider portable recovery/accounting need.
- Backup internet: Reddit HomeNetworking discussion asks about area-wide power failure. eero offers nearby-network failover, Althea has price-aware blockchain routing and billing, Helium has carrier offload. Physical alternate link, power, consent, terms, isolation and bandwidth necessary; blockchain cannot provide connectivity itself and must not gate failover. Reject generic decentralized internet clone.

## Readiness and review
Spot rechecked pinned released Geth 73b431a9e695948ab6b2c483641e0b350a13972c contracts.go 1212–1226 native 32-byte datahash lookup; prior PR11 audit describes consistency repair not independently qualified. Core master de30f6155497c33010697a61bc6f8797789a5491 transaction.h 69–74 finite six-hour nominal data retention. zkSYS 58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e V32 plan draft. No full fresh upstream release/branch/CI audit or runtime testing, do not advance any readiness claim. Prior four SYS-GROW CI successful. No candidate passes distinctive-fit gate. Preserve music provenance candidate.

## Sources
- https://openrepair.org/open-data/insights/2024-report/supporting-data/
- https://therestartproject.org/data-and-insights/data-on-half-a-million-attempted-repairs/
- https://www.reddit.com/r/BuyItForLife/comments/1ue4otj/you_cant_buy_it_for_life_if_you_cant_repair_it/
- https://www.reddit.com/r/fixit/comments/1xhs249/can_i_help_you_replace_a_broken_or_discontinued/
- https://commission.europa.eu/law/law-topic/consumer-protection-law/directive-repair-goods_en
- https://clutch.parts/how-it-works
- https://commonparts.org/
- https://www.openspare.org/en/
- https://replacementparts.app/
- https://3dprintbounty.com/
- https://www.reddit.com/r/homelab/comments/1sxoojd/has_anyone_tried_setting_up_home_servers_for/
- https://www.reddit.com/r/homelab/comments/1tg05tp/how_do_you_do_your_off_site_backups/
- https://relicabackup.com/docs/sharing-storage
- https://docs-new.hexos.com/features/backups/host-a-buddys-backup
- https://sia.tech/how-it-works
- https://www.reddit.com/r/HomeNetworking/comments/1yddijk/backup_internet_when_the_whole_area_loses_power/
- https://docs.althea.net/pages/how-althea-works.html
- https://docs.helium.com/mobile/5g-on-helium/
- https://eero.com/support/articles/what-is-eero-hotspot-backup
- https://www.openhomefoundation.org/papers/choice/
- https://www.home-assistant.io/connectivity/matter/
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/core/vm/contracts.go#L1212-L1226
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-mainnet-deployment-plan.md
