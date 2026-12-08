"""第 3 章练习参考答案：集合

运行：python exercises/solutions/ch03_set_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def unique_in_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def common(a, b):
    return set(a) & set(b)


def only_in_first(a, b):
    return set(a) - set(b)


def symmetric(a, b):
    return set(a) ^ set(b)


def is_subset(a, b):
    return set(a) <= set(b)


def count_unique_words(text):
    words = text.split()
    return len({word.lower() for word in words})


if __name__ == "__main__":
    assert unique_in_order([3, 1, 3, 2]) == [3, 1, 2]
    assert unique_in_order([]) == []
    assert unique_in_order(["a", "b", "a"]) == ["a", "b"]

    assert common({1, 2, 3}, {3, 4}) == {3}
    assert common([1, 2], [2, 3]) == {2}

    assert only_in_first({1, 2, 3}, {3, 4}) == {1, 2}
    assert only_in_first({3, 4}, {1, 2, 3}) == {4}

    assert symmetric({1, 2}, {2, 3}) == {1, 3}

    assert is_subset({1, 2}, {1, 2, 3}) is True
    assert is_subset({1, 4}, {1, 2, 3}) is False

    assert count_unique_words("a A b c") == 3
    assert count_unique_words("") == 0

    print("第 3 章练习全部通过")
