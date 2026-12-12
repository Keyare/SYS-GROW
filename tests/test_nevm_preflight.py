import unittest
from tools.nevm_preflight import check, quantity


def result(i, value):
    return {'jsonrpc': '2.0', 'id': i, 'result': value}


class PreflightTests(unittest.TestCase):
    def test_reordered(self):
        self.assertEqual(check('tanenbaum', [result(2, '0x10'), result(1, '0x1644')])['height'], 16)
    def test_genesis(self):
        self.assertEqual(check('genesis', [result(1, '0xdee1'), result(2, '0x0')])['chain_id'], 57057)
    def test_wrong_network(self):
        with self.assertRaises(ValueError):
            check('tanenbaum', [result(1, '0x39'), result(2, '0x10')])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            check('tanenbaum', [result(1, '0x1644'), result(1, '0x1644')])
    def test_missing(self):
        with self.assertRaises(ValueError):
            check('tanenbaum', [result(1, '0x1644')])
    def test_rpc_error(self):
        with self.assertRaises(ValueError):
            check('tanenbaum', [result(1, '0x1644'), {'jsonrpc':'2.0','id':2,'error':{'code':-1}}])
    def test_malformed(self):
        for invalid in [None, 1, '0x00', '0x', '-0x1', '0xg']:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                quantity(invalid)
