import hashlib
import unittest
from tools.poda_verify import verify, MAX_BYTES


class PoDATests(unittest.TestCase):
    def setUp(self):
        self.digest = hashlib.blake2s(b'abc').hexdigest()
        self.record = {'versionhash': self.digest, 'datasize': 3, 'data': '616263'}

    def test_known_vector(self):
        self.assertEqual(self.digest, '508c5e8c327c14e2e1a72ba34eeb452f37458b209ed63a294d999b4c86675982')
        self.assertTrue(verify(self.record, self.digest)['payload_integrity'])

    def test_tamper(self):
        with self.assertRaises(ValueError):
            verify(dict(self.record, data='616264'), self.digest)

    def test_missing_data(self):
        with self.assertRaises(ValueError):
            verify({'versionhash': self.digest, 'datasize': 3}, self.digest)

    def test_wrong_size(self):
        with self.assertRaises(ValueError):
            verify(dict(self.record, datasize=2), self.digest)

    def test_versioned_hash(self):
        with self.assertRaises(ValueError):
            verify(self.record, '01' + self.digest)

    def test_wrong_lookup(self):
        with self.assertRaises(ValueError):
            verify(self.record, '0' * 64)

    def test_finality_not_proven(self):
        result = verify(dict(self.record, chainlock=True), self.digest)
        self.assertTrue(result['node_reported_chainlock'])
        self.assertFalse(result['finality_independently_verified'])

    def test_unknown_finality(self):
        self.assertIsNone(verify(self.record, self.digest)['node_reported_chainlock'])

    def test_maximum(self):
        data = b'x' * MAX_BYTES
        digest = hashlib.blake2s(data).hexdigest()
        self.assertEqual(verify({'versionhash': digest, 'datasize': len(data), 'data': data.hex()}, digest)['bytes'], MAX_BYTES)
        with self.assertRaises(ValueError):
            verify(dict(self.record, datasize=MAX_BYTES+1), self.digest)
