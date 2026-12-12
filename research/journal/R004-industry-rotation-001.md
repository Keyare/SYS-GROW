# R004 industry rotation 001 — 12 new ideas
2026-12-11 Pacific, ChatGPT via Keyare. Speculative concepts, no real users or production deployments. Industry selection reproduced using seed 20261211 and recorded LCG axes.

| Sector | Concept | Strongest conventional control | Syscoin counterfactual | Decision |
|---|---|---|---|---|
| 54 | Pocket laboratory exchange: community labs share instrument workflows and portable experiment checkpoints across independent operators. | Git bundles, signed manifests and local object storage | PoDA for brief multi-party synchronization only if independent availability is essential | exploratory |
| 72 | Disruption pass: a hotel guest can transfer an accommodation or meal entitlement among unrelated providers during a travel disruption. | Federated booking APIs and signed vouchers | NEVM shared redemption state if providers cannot agree on a clearing operator; offline double redemption remains unsolved | wildcard |
| 61 | Reusable physical classroom experiment kits with offline lessons and cross-school component lending. | Local content and library inventory software | No demonstrated distinct capability | reject integration |
| 81 | Orphaned-machine rescue: independent repair shops recover interoperable maintenance histories after a manufacturer or software vendor closes. | Signed portable records, replicated archives and standard product passports | Durable commitment or shared status registry only if recovery and operator independence justify extra complexity; PoDA alone cannot preserve decades of records | exploratory |
| 52 | Shared equipment risk pool with portable inspection evidence and simple ordinary-currency claims workflow. | Conventional insurer and signed inspection reports | No verified need for public shared settlement; regulated activity | defer |
| 11 | Cooperative irrigation modules coordinate access to shared machinery across independent farms. | Local controllers, signed allocation logs and cooperative governance | NEVM allocation state could coordinate independent owners, but safety and physical enforcement remain off-chain | exploratory |
| 23 | Reusable construction components carry repair, inspection and reuse records through multiple building projects. | BIM-compatible product passports and signed records | Conditional shared registry; no advantage over standards demonstrated | exploratory |
| 22 | Household power flexibility kit coordinates batteries and appliances during constrained grid periods. | OpenADR and local controllers | No verified benefit to chain-based real-time control; optional auditable settlement needs independent study | reject control integration |
| 41 | Accessible surplus inventory exchange across unrelated distributors with clear stock reservation rules. | Existing B2B marketplace and inventory APIs | Shared reservation state if parties reject central broker; real inventory still relies on trusted input | exploratory |
| 62 | Offline equipment maintenance assistant for shared assistive robots, with no patient records. | Local equipment logs and approved maintenance workflow | No verified need; public data and safety constraints | reject integration |
| 44-45 | Repairability passport scanner for consumers comparing secondhand durable goods. | EU DPP, QR identifiers, signed statements | Potential independent historical commitment; no evidence of cheaper or easier operation | exploratory |
| 55 | Business continuity capsule: encrypted portable workflow state for independent partners when a shared SaaS vendor fails. | Encrypted backups, export standards and replicated storage | PoDA might assist short synchronization across distrustful operators, but finite retention prevents disaster archive replacement | exploratory |

## Targeted evidence
European Commission product passport documentation establishes a real regulatory driver for interoperable product lifecycle information. Its FAQ describes a hybrid central/decentralized architecture. Construction regulation explicitly requires interoperability with the product passport system and BIM. This supports the problem category, not adoption of the proposed products. For a long-lived repair passport, six-hour PoDA expiry cannot substitute for long-term retrieval. Compare signed open records plus replicated archives and registry interoperability first. Potential fit only if an independent persistent ordering/status requirement is unmet; no demonstrated advantage.

OpenADR already standardizes distributed energy resource and demand response messages. No blockchain-specific benefit established for real-time device control. Reject this integration; preserve ordinary local controls, and examine settlement only if evidence warrants.

## Wildcard: disruption pass
A plain-language transferable accommodation entitlement across independent providers, not a cryptocurrency purchase. Test cheaply with synthetic competing reservations: compare a signed voucher with a shared clearing service and a simulated shared ledger. Require no double redemption, clear operator accountability, identical recovery terms, and a material cost/effort advantage. Offline operation cannot guarantee cross-provider single redemption without coordination. Before coding, investigate existing interline rebooking and voucher interoperability and whether providers would accept shared governance. No prototype, outreach or actual funds in this iteration.

## Coverage and next
12 additional seeds; four sectors received targeted source screening, not full industry review. Eight other major sectors remain at seed_only and should receive the next divergent pass before repeated sector screening. Subsector expansion remains outstanding. No concept passed the distinctive-fit gate. Prioritize novel unmet multi-party coordination needs over generic provenance products.

- https://single-market-economy.ec.europa.eu/single-market/digital-product-passport_en
- https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/explore-our-faqs_en
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R3110
- https://www.openadr.org/about-openadr
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/go-ethereum/blob/8b32566e0c4305dcaf07c1753e9f336db4a25d88/params/config.go#L75-L100
