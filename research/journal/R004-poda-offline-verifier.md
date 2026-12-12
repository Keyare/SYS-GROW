# R004 extension: offline native PoDA payload verification
Date: 2026-12-11 Pacific. ChatGPT via Keyare. Pinned Core revision de30f6155497c33010697a61bc6f8797789a5491.

Core getnevmblobdata returns versionhash, datasize, mtp, txid and optionally data, height, blockhash and node-reported chainlock. The wallet creates either legacy Keccak or BLAKE2s digest commitments; lookup uses the 32-byte digest, not the 33-byte versioned BLAKE2s encoding. The new tool validates BLAKE2s only, offline. It requires an independently trusted expected digest and does not establish publication or finality. No live node used.

Nine local Python tests passed (0.504 seconds), including a 2 MiB synthetic payload. Reproduce with python -m unittest discover -s tests -v. To inspect a saved RPC result object, use python tools/poda_verify.py fixture.json EXPECTED_64_HEX_DIGEST. No keys, credentials, network writes or paid services.

## Follow-up source observation
In nevmrpc.cpp lines 193–241 and 296–375, ScanBlobs(stats=true) constructs an aggregate object without mtp, but the outer routine unconditionally sorts by mtp. With one stats element a comparator ordinarily need not run, so this is a potential fragility, not a demonstrated bug. Test the actual stats RPC against a local node before drawing conclusions. Field names oldest_mpt and newest_mpt are exactly as implemented, not normalized. The returned counts describe node-retained metadata, not lifetime activity. Do not report an upstream defect without reproducing it.

## Next steps
Compare actual release RPC response with fixture model, test legacy Keccak using an explicitly chosen vetted implementation, measure retention and retrieval across independent local nodes, and assess competing tools. No comparative advantage or demand established.

- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/rpc/nevmrpc.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/services/rpc/wallet/nevmwalletrpc.cpp
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/test/functional/feature_nevm_data.py
