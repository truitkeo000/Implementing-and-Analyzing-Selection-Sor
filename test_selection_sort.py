"""
File: test_selection_sort.py
Author: Keona Truitt
Course: AD 325
Description:
Unit tests for the Selection Sort algorithm.
"""

import unittest
from selection_sort import selection_sort, selection_sort_descending


class TestSelectionSort(unittest.TestCase):

    # -------- Normal Cases --------

    def test_random_list(self):
        numbers = [64, 25, 12, 22, 11]

        self.assertEqual(
            selection_sort(numbers),
            [11, 12, 22, 25, 64]
        )

    def test_already_sorted_list(self):
        numbers = [1, 2, 3, 4, 5]

        self.assertEqual(
            selection_sort(numbers),
            [1, 2, 3, 4, 5]
        )

    def test_descending_list(self):
        numbers = [5, 4, 3, 2, 1]

        self.assertEqual(
            selection_sort(numbers),
            [1, 2, 3, 4, 5]
        )

    def test_all_same_values(self):
        numbers = [7, 7, 7, 7]

        self.assertEqual(
            selection_sort(numbers),
            [7, 7, 7, 7]
        )

    # -------- Edge Cases --------

    def test_empty_list(self):

        self.assertEqual(
            selection_sort([]),
            []
        )

    def test_single_element_list(self):

        self.assertEqual(
            selection_sort([10]),
            [10]
        )

    # -------- Optional Enhancement --------

    def test_descending_sort(self):
        numbers = [64, 25, 12, 22, 11]

        self.assertEqual(
            selection_sort_descending(numbers),
            [64, 25, 22, 12, 11]
        )


if __name__ == "__main__":
    unittest.main()
