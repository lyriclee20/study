"""第 2 章练习：元组

先自己完成 6 个函数，再运行：
    python exercises/ch02_tuple_exercises.py

参考答案：exercises/solutions/ch02_tuple_solutions.py
"""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def min_max(nums):
    """返回 (最小值, 最大值)；空列表返回 (None, None)。"""
    # TODO
    if not(nums):
        return (None, None)
    return min(nums), max(nums)
    pass


def distance(p1, p2):
    """返回两点之间的欧氏距离。

    p1、p2 都是 (x, y) 形式的元组。
    distance((0, 0), (3, 4)) -> 5.0
    """
    # TODO: 先用解包拿到坐标，再套用距离公式
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)
    pass


def split_name(full_name):
    """把 "Ada Lovelace" 拆成 ("Ada", "Lovelace")。

    只按第一个空格拆分；去掉首尾多余空格。
    """
    # TODO: split 后转成元组
    # first_name, last_name = full_name.split(" ")
    # return first_name, last_name
    parts = full_name.strip().split(" ", 1)
    return tuple(parts)
    pass


def swap(a, b):
    """返回交换后的 (b, a)。"""
    # TODO
    a, b = b, a
    return (a, b)
    pass


def append_to_inner(t, value):
    """向元组 t 内部的列表追加 value，并返回 t 本身。

    例如 t = (1, [2, 3])，append_to_inner(t, 4) 后 t 变成 (1, [2, 3, 4])。
    """
    # TODO: 元组不可变，但内部的列表可变
    t[1].append(value)
    return t
    pass


def safe_get(t, index):
    """返回 t[index]；索引越界返回 None。"""
    # TODO: 注意支持负数索引
    return None if index >= len(t) else t[index]
    pass


if __name__ == "__main__":
    assert min_max([7, 2, 9, 4]) == (2, 9), "第 1 题"
    assert min_max([]) == (None, None), "第 1 题：空列表"

    assert distance((0, 0), (3, 4)) == 5.0, "第 2 题"
    assert distance((1, 1), (1, 1)) == 0.0, "第 2 题：同一点"

    assert split_name("Ada Lovelace") == ("Ada", "Lovelace"), "第 3 题"
    assert split_name("  Ada Lovelace  ") == ("Ada", "Lovelace"), "第 3 题：空格"

    assert swap(1, 2) == (2, 1), "第 4 题"
    assert swap("a", "b") == ("b", "a"), "第 4 题：字符串"

    t = (1, [2, 3])
    result = append_to_inner(t, 4)
    assert t == (1, [2, 3, 4]), "第 5 题：内部列表应被修改"
    assert result is t, "第 5 题：应返回原元组"

    assert safe_get((10, 20, 30), 1) == 20, "第 6 题"
    assert safe_get((10, 20, 30), -1) == 30, "第 6 题：负数索引"
    assert safe_get((10, 20, 30), 5) is None, "第 6 题：越界"
    assert safe_get((), 0) is None, "第 6 题：空元组"

    print("第 2 章练习全部通过")
