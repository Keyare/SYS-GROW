import json
import unittest
from pathlib import Path
from tools.validate import validate

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(Path('experiments/example.json').read_text())
    def test_example(self):
        validate(self.record)
    def test_missing(self):
        del self.record['metric']
        with self.assertRaises(ValueError):
            validate(self.record)
    def test_completed_needs_evidence(self):
        self.record['status'] = 'completed'
        with self.assertRaises(ValueError):
            validate(self.record)
