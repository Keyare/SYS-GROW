"""Offline verification of a Core getnevmblobdata response (BLAKE2s only)."""
import argparse
import hashlib
import json
import re
from pathlib import Path

HEX32 = re.compile(r'[0-9a-fA-F]{64}')
HEXDATA = re.compile(r'(?:[0-9a-fA-F]{2})+')
MAX_BYTES = 2 * 1024 * 1024


def verify(record, expected):
    if not isinstance(expected, str) or not HEX32.fullmatch(expected):
        raise ValueError('Expected 32-byte BLAKE2s digest, not a versioned commitment')
    if not isinstance(record, dict):
        raise ValueError('Expected RPC result object')
    digest = record.get('versionhash')
    if not isinstance(digest, str) or digest.lower() != expected.lower():
        raise ValueError('Unexpected lookup digest')
    raw = record.get('data')
    size = record.get('datasize')
    if type(size) is not int or not 0 < size <= MAX_BYTES:
        raise ValueError('Invalid data size')
    if not isinstance(raw, str) or len(raw) != size * 2 or not HEXDATA.fullmatch(raw):
        raise ValueError('Missing, malformed or wrong-length data')
    if hashlib.blake2s(bytes.fromhex(raw)).hexdigest() != expected.lower():
        raise ValueError('Payload digest mismatch')
    locked = record.get('chainlock')
    if locked is not None and type(locked) is not bool:
        raise ValueError('Invalid chainlock field')
    return {'bytes': size, 'digest': expected.lower(), 'payload_integrity': True,
            'node_reported_chainlock': locked, 'finality_independently_verified': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fixture', type=Path)
    parser.add_argument('expected_digest')
    args = parser.parse_args()
    try:
        with args.fixture.open('rb') as f:
            raw = f.read(5 * 1024 * 1024 + 1)
        if len(raw) > 5 * 1024 * 1024:
            raise ValueError('Input too large')
        print(json.dumps(verify(json.loads(raw), args.expected_digest)))
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Verification failed: {exc}\n')


if __name__ == '__main__':
    main()
