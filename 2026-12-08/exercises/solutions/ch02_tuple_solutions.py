"""第 2 章练习参考答案：元组

运行：python exercises/solutions/ch02_tuple_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def min_max(nums):
    if not nums:
        return (None, None)
    return (min(nums), max(nums))


def distance(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5


def split_name(full_name):
    parts = full_name.strip().split(" ", 1)
    return tuple(parts)


def swap(a, b):
    return (b, a)


def append_to_inner(t, value):
    def split_name(full_name):
        parts = full_name.strip().split(" ", 1)
        return tuple(parts)


def safe_get(t, index):
    if -len(t) <= index < len(t):
        return t[index]
    return None


if __name__ == "__main__":
    assert min_max([7, 2, 9, 4]) == (2, 9)
    assert min_max([]) == (None, None)

    assert distance((0, 0), (3, 4)) == 5.0
    assert distance((1, 1), (1, 1)) == 0.0

    assert split_name("Ada Lovelace") == ("Ada", "Lovelace")
    assert split_name("  Ada Lovelace  ") == ("Ada", "Lovelace")

    assert swap(1, 2) == (2, 1)
    assert swap("a", "b") == ("b", "a")

    t = (1, [2, 3])
    result = append_to_inner(t, 4)
    assert t == (1, [2, 3, 4])
    assert result is t

    assert safe_get((10, 20, 30), 1) == 20
    assert safe_get((10, 20, 30), -1) == 30
    assert safe_get((10, 20, 30), 5) is None
    assert safe_get((), 0) is None

    print("第 2 章练习全部通过")
