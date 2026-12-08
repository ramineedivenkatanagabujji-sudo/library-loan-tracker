import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = str(Path(self.temp.name) / 'test.db')

    def cli(self, *args):
        return subprocess.run([sys.executable, str(Path(__file__).with_name('tracker.py')), '--db', self.db, *args], capture_output=True, text=True)

    def ok(self, expected, *args):
        result = self.cli(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), expected)

    def error(self, expected, *args):
        result = self.cli(*args)
        self.assertEqual(result.returncode, 1)
        self.assertIn(expected, result.stderr)

    def test_ac01_borrow(self):
        self.ok('Borrowed B1 by M1', 'borrow', 'B1', 'M1')
        self.ok('B1 M1', 'list')

    def test_ac02_duplicate(self):
        self.ok('Borrowed B1 by M1', 'borrow', 'B1', 'M1')
        self.error('Book already on loan', 'borrow', 'B1', 'M2')
        self.ok('B1 M1', 'list')

    def test_ac03_return_and_reborrow(self):
        self.ok('Borrowed B1 by M1', 'borrow', 'B1', 'M1')
        self.ok('Returned B1', 'return', 'B1')
        self.ok('No active loans', 'list')
        self.ok('Borrowed B1 by M2', 'borrow', 'B1', 'M2')
        self.ok('B1 M2', 'list')

    def test_ac04_unknown_return(self):
        self.ok('Borrowed B1 by M1', 'borrow', 'B1', 'M1')
        self.error('No active loan', 'return', 'B2')
        self.ok('B1 M1', 'list')

    def test_ac05_validation(self):
        for bad in ('', 'lower', 'A B', 'X'*21, "B';DROP"):
            with self.subTest(bad=bad):
                self.error('IDs must contain', 'borrow', bad, 'M1')
                self.error('IDs must contain', 'borrow', 'B1', bad)
        self.ok('Borrowed '+ 'X'*20 + ' by M1', 'borrow', 'X'*20, 'M1')
        self.ok('X'*20 + ' M1', 'list')

    def test_ac06_persistence_and_order(self):
        self.ok('Borrowed B2 by M2', 'borrow', 'B2', 'M2')
        self.ok('Borrowed B1 by M1', 'borrow', 'B1', 'M1')
        self.ok('B1 M1\nB2 M2', 'list')
        self.ok('B1 M1\nB2 M2', 'list')


if __name__ == '__main__':
    unittest.main()
