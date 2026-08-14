"""bubble_sort 的单元测试（pytest）。

运行方式：
    python -m pytest test_bubble_sort.py -v
"""

import random

import pytest

from bubble_sort import bubble_sort


def test_empty_list():
    assert bubble_sort([]) == []


def test_single_element():
    assert bubble_sort([5]) == [5]


def test_already_sorted():
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_reverse_sorted():
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_duplicates():
    assert bubble_sort([3, 1, 3, 2, 3]) == [1, 2, 3, 3, 3]


def test_negative_and_zero():
    assert bubble_sort([0, -3, 7, -1, 0]) == [-3, -1, 0, 0, 7]


def test_strings():
    assert bubble_sort(["banana", "apple", "cherry", "date"]) == [
        "apple",
        "banana",
        "cherry",
        "date",
    ]


def test_floats():
    assert bubble_sort([2.5, 0.1, -1.0, 3.14]) == [-1.0, 0.1, 2.5, 3.14]


def test_sorts_in_place():
    data = [3, 1, 2]
    result = bubble_sort(data)
    # 原地排序：应返回同一个列表对象
    assert result is data
    assert data == [1, 2, 3]


def test_random_lists():
    """随机数据 × 100 组，与内置 sorted() 结果对比。"""
    rng = random.Random(42)
    for _ in range(100):
        data = [rng.randint(-1000, 1000) for _ in range(rng.randint(0, 100))]
        expected = sorted(data)
        assert bubble_sort(data) == expected


@pytest.mark.parametrize(
    "data",
    [
        [],
        [1],
        [1, 2, 3],
        [3, 2, 1],
        [1, 1, 1],
        [7, 7, 7, 7],
    ],
)
def test_parametrized(data):
    assert bubble_sort(data.copy()) == sorted(data)
