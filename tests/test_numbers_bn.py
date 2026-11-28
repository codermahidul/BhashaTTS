import unittest
from src.text.numbers_bn import BN_0_TO_99, number_0_to_99_to_bn


class TestNumbersBn(unittest.TestCase):
    def test_coverage_0_to_99(self):
        self.assertEqual(set(BN_0_TO_99.keys()), set(range(100)))
        for val in BN_0_TO_99.values():
            self.assertIsInstance(val, str)
            self.assertTrue(len(val.strip()) > 0)

    def test_sample_mappings(self):
        self.assertEqual(number_0_to_99_to_bn(0), "শূন্য")
        self.assertEqual(number_0_to_99_to_bn(21), "একুশ")
        self.assertEqual(number_0_to_99_to_bn(25), "পঁচিশ")
        self.assertEqual(number_0_to_99_to_bn(35), "পঁয়ত্রিশ")
        self.assertEqual(number_0_to_99_to_bn(99), "নিরানব্বই")

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            number_0_to_99_to_bn(-1)
        with self.assertRaises(ValueError):
            number_0_to_99_to_bn(100)


if __name__ == "__main__":
    unittest.main()