import unittest
from main import permutations, combinations

class TestPermutationsAndCombinations(unittest.TestCase):

    # Normal Test Cases

    def test_normal_case_1(self):
        # n = 5, r = 3
        self.assertEqual(permutations(5, 3), 60)
        self.assertEqual(combinations(5, 3), 10)

    def test_normal_case_2(self):
        # n = 10, r = 2
        self.assertEqual(permutations(10, 2), 90)
        self.assertEqual(combinations(10, 2), 45)

    def test_normal_case_3(self):
        # n = 7, r = 4
        self.assertEqual(permutations(7, 4), 840)
        self.assertEqual(combinations(7, 4), 35)

    # Edge Test Cases

    def test_edge_case_r_equals_zero(self):
        # r = 0 → only 1 way to choose or arrange nothing
        self.assertEqual(permutations(5, 0), 1)
        self.assertEqual(combinations(5, 0), 1)

    def test_edge_case_r_equals_n(self):
        # r = n → full arrangement or full selection
        self.assertEqual(permutations(4, 4), 24)
        self.assertEqual(combinations(4, 4), 1)

    def test_edge_case_n_equals_zero(self):
        # n = 0, r = 0 → mathematically defined as 1
        self.assertEqual(permutations(0, 0), 1)
        self.assertEqual(combinations(0, 0), 1)


if __name__ == "__main__":
    unittest.main()
