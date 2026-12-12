# R004: application opportunity screen
Date: 2026-12-11 Pacific. AI-assisted by ChatGPT, operator Keyare. No paid API calls or external outreach.

## Screening decisions
| Candidate | Evidence of problem category | Existing alternative | Decision and test |
|---|---|---|---|
| Cross-organization document integrity | NIST digital evidence preservation guidance; C2PA content integrity and provenance | OpenTimestamps (free public calendars), signed manifests, C2PA | Explore only if a consenting partner needs programmable multi-party audit receipts or a feature not met by existing tools. Compare verification success, costs and latency; use synthetic data only. |
| Supply-chain event audit | GS1 EPCIS standard defines shared visibility events | Existing EPCIS repositories and signed audit logs | Defer until two independent participants identify a shared trust or reconciliation problem. Preserve EPCIS interoperability; never publish commercially sensitive raw data. |
| Credential verification | W3C VC data model defines issuer/holder/verifier and status mechanisms | Signed credentials and existing status systems | Defer until a real issuer/verifier needs an independent shared registry; avoid personal data on-chain, test status/privacy and offline alternatives. |
| Software build attestations | Sigstore describes identity-based signing and transparency logging | Sigstore/Cosign/Rekor | Do not build a replacement without an unmet assurance requirement. Evaluate integration only if measurable incremental value beyond current transparency log exists. |

Syscoin documentation confirms production NEVM and Core capabilities; Genesis is a testnet. Neither a standards document nor availability of smart contracts demonstrates paying customers or comparative advantage. No application is approved for deployment. First candidate is a conditional research lead because an offline proof prototype is inexpensive, not because demand is established.

## Synthetic batching test
Run node tools/r004_batch_model.cjs. The same function and six tests were executed in the current JavaScript tool environment. With 1,000 records, a hypothetical fixed cost of one unit per anchor and 0.01 units per record for other overhead, the model gives 1.01, 0.11, 0.02 and 0.011 cost units per record for batch sizes 1, 10, 100 and 1,000. These are not observed fees, throughput or commercial savings. Aggregation is not unique to Syscoin; OpenTimestamps already aggregates proofs. Larger batches can add delay and operational complexity.

## Pilot gate
After human-approved recruitment of consenting prospective users, document their existing workflow and unmet requirement. Compare an offline signed log, OpenTimestamps and a local/testnet Syscoin prototype using identical synthetic files. Preregister verification success, setup time, end-to-end cost, latency, privacy and maintenance metrics. Stop if no unmet requirement exists or the baseline performs equally well. Do not put documents, identifiers or low-entropy raw hashes on a public chain; commitments alone do not prove authorship, correctness or legal admissibility. No users recruited in this iteration.

## Sources (retrieved 2026-12-11)
- https://docs.syscoin.org/docs/intro/status
- https://docs.syscoin.org/docs/architecture/data-availability
- https://www.nist.gov/publications/digital-evidence-preservation-considerations-evidence-handlers
- https://opentimestamps.org/
- https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html
- https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis-
- https://www.w3.org/TR/vc-data-model/
- https://docs.sigstore.dev/cosign/signing/overview/
- https://docs.sigstore.dev/logging/overview/
