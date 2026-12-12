# R004 persistent research archive fixture
2026-12-11 Pacific. Actual local Python execution, synthetic data only. No real repository or user files deleted.

Result: 1,000/1,000 events verified from an on-disk mirror after deleting the temporary original file. 14/14 assertions passed. 32-byte count-bound commitment; 320 bytes of sibling hashes per inclusion proof; compact JSON mirror with per-record proofs 813,781 bytes. Single run build 4.58 ms, verification of 1,000 records 12.56 ms; not a benchmark. Local executed source SHA256 62e5a6a2871cf56ab697f1429ab921421fdd99706968149452ed619f8b17d4c5.

## Negative tests
- PASS: all records recovered
- PASS: changed evidence rejected
- PASS: changed position rejected
- PASS: wrong count rejected
- PASS: wrong root rejected
- PASS: changed sibling rejected
- PASS: short path rejected
- PASS: extra path rejected
- PASS: negative index rejected
- PASS: padding index rejected
- PASS: singleton verified
- PASS: duplicate count bound
- PASS: odd-size proof verified
- PASS: missing archive record detected

## Implication
A separately retained trusted commitment detects changes to an independently retained archive. It cannot reconstruct missing data, establish provenance without signatures, prove scientific truth, or certify chain finality. This is an offline application Merkle tree, not a Syscoin transaction proof. Chain inclusion must be verified separately using Core and independently established finality. A conventional timestamp or transparency log can supply the same root. No distinctive advantage yet.

## Next
Compare per-record proofs versus entire-batch reconstruction and shared tree storage; archive cost matters. Integrate signed synthetic events and actual isolated Core regtest transaction inclusion when a daemon is available; compare Rootstock, Bitcoin/OpenTimestamps and signed transparency logs at equivalent security and recovery requirements. No mainnet writes, spend or real operator outreach. 

- https://github.com/Keyare/SYS-GROW/blob/8b8ba2f7c97e192b4d4574147160dabbe99c4218/research/journal/R004-permanent-research-checkpoint.md
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/rpc/txoutproof.cpp#L22-L175
