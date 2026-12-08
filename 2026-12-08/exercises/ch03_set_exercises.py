"""第 3 章练习：集合

先自己完成 6 个函数，再运行：
    python exercises/ch03_set_exercises.py

参考答案：exercises/solutions/ch03_set_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def unique_in_order(items):
    """去重并保持每个元素第一次出现的顺序，返回列表。"""
    # TODO: 用 set 记录见过的元素
    return list(dict.fromkeys(items))
    pass


def common(a, b):
    """返回 a 和 b 的交集（set）。"""
    # TODO
    return set(a) & set(b)
    pass


def only_in_first(a, b):
    """返回只在 a 中、不在 b 中的元素（set）。"""
    # TODO: 注意差集方向
    return set(a) - set(b)
    pass


def symmetric(a, b):
    """返回 a 和 b 的对称差（set）。"""
    # TODO
    return set(a) ^ set(b)
    pass


def is_subset(a, b):
    """判断 a 是否为 b 的子集，返回 bool。"""
    # TODO
    if a <= b :
        return True
    else :
        return False
    pass


def count_unique_words(text):
    """统计不重复单词数，忽略大小写；空字符串返回 0。

    简单按空格拆分即可，不考虑标点。
    """
    # TODO: split + lower + set
    if not text:
        return 0
    l_text = text.lower().split(" ")
    return len(set(l_text))

    pass


if __name__ == "__main__":
    assert unique_in_order([3, 1, 3, 2]) == [3, 1, 2], "第 1 题"
    assert unique_in_order([]) == [], "第 1 题：空列表"
    assert unique_in_order(["a", "b", "a"]) == ["a", "b"], "第 1 题：字符串"

    assert common({1, 2, 3}, {3, 4}) == {3}, "第 2 题"
    assert common([1, 2], [2, 3]) == {2}, "第 2 题：接受列表"

    assert only_in_first({1, 2, 3}, {3, 4}) == {1, 2}, "第 3 题"
    assert only_in_first({3, 4}, {1, 2, 3}) == {4}, "第 3 题：方向"

    assert symmetric({1, 2}, {2, 3}) == {1, 3}, "第 4 题"

    assert is_subset({1, 2}, {1, 2, 3}) is True, "第 5 题"
    assert is_subset({1, 4}, {1, 2, 3}) is False, "第 5 题：不是子集"

    assert count_unique_words("a A b c") == 3, "第 6 题"
    assert count_unique_words("") == 0, "第 6 题：空字符串"

    print("第 3 章练习全部通过")
