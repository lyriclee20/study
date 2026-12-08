"""第 5 章练习：可变与不可变

先自己完成 7 个函数，再运行：
    python exercises/ch05_mutability_exercises.py

另外，第 5 章正文 5.11 节有 7 道“先预测”题，答案在参考答案文件顶部。
参考答案：exercises/solutions/ch05_mutability_solutions.py
"""

import copy
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def alias_demo():
    """创建 a = [1, 2]，让 b 和 a 指向同一列表，b 追加 3，返回 a。"""
    # TODO
    pass


def copy_demo():
    """创建 a = [1, 2]，复制一份给 b，b 追加 3，返回 (a, b)。"""
    # TODO
    pass


def mutate_list(lst):
    """原地追加 99，并返回 lst 本身。"""
    # TODO
    pass


def rebind_list(lst):
    """让参数重新指向 [9, 9] 并返回它（不要修改原列表）。"""
    # TODO
    pass


def make_matrix(rows, cols):
    """返回 rows 行、cols 列的零矩阵，每一行必须是独立列表。"""
    # TODO: 不要用 [[0] * cols] * rows
    pass


def safe_append(value, acc=None):
    """把 value 追加到 acc；acc 为 None 时新建列表。

    连续调用 safe_append(1)、safe_append(2) 不能共享同一个默认列表。
    """
    # TODO
    pass


def deep_copy_nested(data):
    """返回 data 的深拷贝。"""
    # TODO: 使用 copy.deepcopy
    pass


if __name__ == "__main__":
    assert alias_demo() == [1, 2, 3], "第 1 题"

    a, b = copy_demo()
    assert a == [1, 2], "第 2 题：a 不应被修改"
    assert b == [1, 2, 3], "第 2 题：b 应为追加后的列表"
    assert a is not b, "第 2 题：应是两个不同对象"

    data = [1, 2]
    result = mutate_list(data)
    assert data == [1, 2, 99], "第 3 题：应原地修改"
    assert result is data, "第 3 题：应返回原列表"

    data = [1, 2]
    result = rebind_list(data)
    assert data == [1, 2], "第 4 题：原列表不应被修改"
    assert result == [9, 9], "第 4 题：应返回新列表"

    matrix = make_matrix(3, 2)
    assert matrix == [[0, 0], [0, 0], [0, 0]], "第 5 题：初始矩阵"
    matrix[0][0] = 1
    assert matrix[1][0] == 0, "第 5 题：各行必须独立"
    assert len({id(row) for row in matrix}) == 3, "第 5 题：行对象应不同"

    assert safe_append(1) == [1], "第 6 题：第一次"
    assert safe_append(2) == [2], "第 6 题：第二次不能共享列表"

    base = [0]
    result = safe_append(9, base)
    assert base == [0, 9], "第 6 题：传入列表时应原地追加"
    assert result is base, "第 6 题：应返回传入的列表"

    original = {"scores": [90, 85], "tags": ["a"]}
    copied = deep_copy_nested(original)
    copied["scores"].append(100)
    copied["tags"].append("b")
    assert original == {"scores": [90, 85], "tags": ["a"]}, "第 7 题：原数据不能变"
    assert copied == {"scores": [90, 85, 100], "tags": ["a", "b"]}, "第 7 题：副本"

    print("第 5 章练习全部通过")
