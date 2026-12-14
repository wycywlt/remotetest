import unittest


def bubble_sort(arr):
    """冒泡排序，返回升序排列的新列表。"""
    result = list(arr)
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:  # 本轮未发生交换，说明已经有序，提前结束
            break
    return result


class TestBubbleSort(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(bubble_sort([]), [])

    def test_single_element(self):
        self.assertEqual(bubble_sort([5]), [5])

    def test_already_sorted(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_unsorted(self):
        self.assertEqual(bubble_sort([64, 34, 25, 12, 22, 11, 90]),
                         [11, 12, 22, 25, 34, 64, 90])

    def test_duplicates(self):
        self.assertEqual(bubble_sort([3, 1, 2, 1, 3]), [1, 1, 2, 3, 3])

    def test_negative_numbers(self):
        self.assertEqual(bubble_sort([-1, 5, -10, 0, 8]), [-10, -1, 0, 5, 8])


if __name__ == "__main__":
    unittest.main()
