import unittest
from examples.finite_evidence import hypothesis_a, hypothesis_b


class TestFiniteEvidence(unittest.TestCase):
    def test_observed_agreement(self):
        self.assertEqual([hypothesis_a(n) for n in range(4)], [hypothesis_b(n) for n in range(4)])

    def test_exact_counterexample(self):
        self.assertEqual((hypothesis_a(4), hypothesis_b(4)), (16, 40))

    def test_more_holdouts(self):
        for n in range(4, 20):
            self.assertGreater(hypothesis_b(n), hypothesis_a(n))


if __name__ == '__main__':
    unittest.main()
