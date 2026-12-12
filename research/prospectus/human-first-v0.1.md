# SYS-GROW human-first opportunity prospectus (v0.1)
Retrieved 2026-12-11 Pacific. Owner direction: build for ordinary humans, solve genuine problems, make blockchain a supporting technology rather than mandatory front-end complexity. This is a research proposal, not a forecast or validated business plan.

## Product requirements
- Familiar UI, accessibility, predictable ordinary-currency costs, no seed phrase, token purchase, bridge or wallet requirement for ordinary non-financial workflows. Explain relevant blockchain use and data handling honestly; never conceal financial exposure, custody, fees, irreversibility or retention. Provide optional technical verification.
- Benchmark against the best conventional alternative; blockchain must earn its place. Measure task completion, error/recovery rate, time, actual cost, repeat usage and willingness to pay. User testing requires informed consent and maintainer approval; no recruitment or outreach occurred.
- Distinguish product value, operating economics and protocol activity from token speculation. No price targets, artificial demand, purchases, investment promises or AI resource-acquisition objective.

## Sentiment evidence
| Source and field dates | Observation | Limit |
|---|---|---|
| Verasight APSA omnibus Sep 25–30 2026; n=1000 US adults | 46.9% negative, 39.6% neutral, 13.5% positive | US attitudes, not global; reported MoE ±3.3pp |
| Gallup June 1–15 2026; n=2043 US adults; published Sep 21 | 9% current ownership vs 14% in 2025 | Ownership not everyday payment use |
| Research Co May 12–14 2026; n=1002 Canadian adults; published June 4 | 49% believe crypto used for money laundering in province; 56% support ATM ban | Perceptions not actual crime incidence |
| Visa Money Travels Sep 24 2026; >2000 Canadian respondents | Stated stablecoin adoption intent 18% vs 42% with hypothetical bank-equivalent protections | Industry sponsor; hypothetical intent, not observed adoption |
| Pew January 2026; published June 8 | About one fifth of US adults have ever used/invested/traded crypto | Ever-use differs from Gallup current ownership |
| BIS 2026 household survey, 31 economies, March–April | Understanding varies across economies; international payment benefits identified | Market-specific evidence needed |

Public discussion sample (convenience sample, not representative): May 28 r/CryptoCurrency thread describes complexity of bridging, wallets, gas and competition from ordinary banking apps. April 23 r/UI_Design thread proposes a message-like interface. Reddit avatar shutdown discussion includes users valuing creative identity and community despite discontinuation; avoid treating vocal communities as representative of all people.

## Product case studies
| Case | Evidence | Lesson |
|---|---|---|
| Stripe | Merchants can receive fiat settlement; integration abstracts crypto conversion | Familiar business workflows and predictable settlement; no proof that abstraction alone causes adoption |
| Helium | Operator reports paying carrier traffic; Aug 2026 update also disclosed impending pilot disconnection | Tie infrastructure to paid physical service; scrutinize retention, revenue and subsidies, not node count |
| TradeLens | Maersk/IBM ended service in 2022 citing inadequate commercial viability | Even major partners and technical viability do not guarantee sufficient adoption |
| Reddit collectible avatars | Admin announced creator program sunset and wallet export deadline Feb 4 2026; users petitioned to retain program | Genuine niche enthusiasm does not ensure sustainability; ownership/recovery should survive platform closure |

## Provisional shortlist (not market-validated)
1. **Independent delivery and document receipt** — humans/businesses need proof of what file was delivered and when. Conventional baseline: email receipt, signed PDF, cloud version history, OpenTimestamps. Prototype: local upload/hash/export/verify receipt using synthetic content; no document on public chain, optional verifiable commitment, distinguish timestamp from authorship or legal proof. Core PoDA retention is finite and not automatically required; test whether plain signatures or timestamping are better. Low cost; demand unknown.
2. **Proof of availability for software/data services** — operators need independent checks of whether expected data can be retrieved. Benchmark ordinary monitoring and alternative DA. Extend existing PoDA verifier, test local retention and failure behavior. Developer-facing but supports a human operational problem; paid demand unknown.
3. **Cross-border invoice/remittance workflow** — real cost problem evidenced by World Bank datasets; existing fintechs strong. Compare corridor-specific total costs, FX, settlement and recovery. Do not build custody, handle money or assume current Syscoin stablecoin liquidity, integrations or regulatory feasibility. High dependencies; research only.
4. **Privacy-preserving credential verification** — consent and data minimization; baseline signed credentials; zkSYS/PQ-specific proposals gated on actual production qualification. Demand unverified.

First prototype recommendation: receipt workflow because it can be tested without network credentials, spending, or personal data. This is a feasibility decision, not a commercial ranking proven by users. Next: synthetic task benchmark comparing familiar workflow and optional blockchain proof with conventional baseline, then preregister consenting non-crypto user pilot before outreach.

## Suggested pilot gates (proposed, not observed)
At least 10 consenting target users, no token purchase, 80% or better unaided completion of core task within two minutes, no critical misunderstanding of privacy or finality, and measurable benefit against conventional baseline. Record all failures, sample limits and realistic operating costs. Stop or remove blockchain component if no added value. Do not treat pilot as proof of broad demand.

## Sources
- https://data.verasight.io/money/crypto-has-far-more-critics-than-fans/
- https://news.gallup.com/poll/714590/crypto-ownership-falls-2025-high.aspx
- https://researchco.ca/2026/06/04/crypto-canada/
- https://www.visa.ca/en_CA/about-visa/newsroom/press-releases/consumer-protection-could-more-than-double-stablecoin-adoptions-among-canadians.html
- https://www.bis.org/publications/qr-202612/households-views-digital-innovation
- https://www.pewresearch.org/short-reads/2026/06/08/about-1-in-5-americans-have-used-crypto-republicans-use-has-ticked-up/
- https://www.reddit.com/r/CryptoCurrency/comments/1tq02ga/why_does_using_btc_still_require_so_many_steps/
- https://www.reddit.com/r/UI_Design/comments/1stnhgb/is_crypto_wallet_ux_still_too_complicated_or_are/
- https://support.stripe.com/questions/understanding-stripes-crypto-products?locale=en-GB
- https://www.helium.com/blog/industrial-shifts-aren%E2%80%99t-linear-a-metrics-update
- https://www.maersk.com/news/articles/2022/11/29/maersk-and-ibm-to-discontinue-tradelens/
- https://www.reddit.com/r/CollectibleAvatars/comments/1n2lajo/closing_up_the_shop/
- https://www.reddit.com/r/avatartrading/comments/1n3e9iq
- https://datacatalog.worldbank.org/search/dataset/0037898/remittance-prices-worldwide
- https://opentimestamps.org/
