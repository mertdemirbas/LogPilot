import io
import unittest
import logpilot as lp


class SummaryTests(unittest.TestCase):
    def summary(self, text):
        return lp.summarize(io.StringIO(text))

    def test_empty(self):
        self.assertEqual(self.summary('')['lines'], 0)

    def test_levels(self):
        self.assertEqual(self.summary('INFO ok\nwarn test\nERR issue\n')['levels'], {'ERROR': 1, 'INFO': 1, 'WARNING': 1})

    def test_oracle(self):
        self.assertEqual(self.summary('ORA-00942\nTNS-12541\n')['oracle_codes'], {'ORA-00942': 1, 'TNS-12541': 1})

    def test_oracle_deduplicated_per_line(self):
        self.assertEqual(self.summary('ORA-00942 ora-00942\n')['oracle_codes'], {'ORA-00942': 1})

    def test_oracle_without_level(self):
        self.assertEqual(self.summary('ORA-00001\n')['levels'], {'ERROR': 1})

    def test_unknown(self):
        self.assertEqual(self.summary('some message\n')['levels'], {'UNKNOWN': 1})

    def test_long_line(self):
        r = self.summary('x' * (lp.MAX_LINE * 2) + '\nINFO next\n')
        self.assertEqual((r['lines'], r['truncated_lines'], r['levels']), (2, 1, {'INFO': 1, 'UNKNOWN': 1}))

    def test_no_raw_text(self):
        self.assertNotIn('PRIVATE_TOKEN', str(self.summary('ERROR PRIVATE_TOKEN\n')))


if __name__ == '__main__':
    unittest.main()
