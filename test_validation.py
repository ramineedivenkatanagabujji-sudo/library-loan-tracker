"""Additional validation of the same backend used by app.py."""
import tempfile
import unittest
from pathlib import Path
from tracker import run

class EdgeTests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.db = str(Path(t.name) / 'loans.db')

    def test_empty_and_repeat_return(self):
        self.assertEqual(run(self.db, 'list'), 'No active loans')
        run(self.db, 'borrow', 'B1', 'M1')
        run(self.db, 'return', 'B1')
        with self.assertRaisesRegex(ValueError, 'No active loan'):
            run(self.db, 'return', 'B1')
        self.assertEqual(run(self.db, 'list'), 'No active loans')

    def test_boundaries_and_unicode(self):
        self.assertEqual(run(self.db, 'borrow', 'A', 'Z'*20), 'Borrowed A by ' + 'Z'*20)
        self.assertEqual(run(self.db, 'borrow', 'B-2', 'M-2'), 'Borrowed B-2 by M-2')
        for bad in ('é', 'Ａ', ' B1', 'B1\n', 'X'*21):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, 'IDs must contain'):
                    run(self.db, 'borrow', bad, 'M3')
        self.assertEqual(run(self.db, 'list'), 'A '+ 'Z'*20 + '\nB-2 M-2')

    def test_sample_workflow(self):
        for book, member in [('B2','M2'), ('B3','M3')]:
            run(self.db, 'borrow', book, member)
        self.assertEqual(run(self.db, 'list'), 'B2 M2\nB3 M3')
        for book in ('B2', 'B3'):
            with self.assertRaisesRegex(ValueError, 'Book already on loan'):
                run(self.db, 'borrow', book, 'M9')
        self.assertEqual(run(self.db, 'list'), 'B2 M2\nB3 M3')

    def test_multiple_copies_one_member(self):
        run(self.db, 'borrow', 'B2', 'M1')
        run(self.db, 'borrow', 'B1', 'M1')
        self.assertEqual(run(self.db, 'list'), 'B1 M1\nB2 M1')
        run(self.db, 'return', 'B2')
        self.assertEqual(run(self.db, 'list'), 'B1 M1')

if __name__ == '__main__':
    unittest.main()
