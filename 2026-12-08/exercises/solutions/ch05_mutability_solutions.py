"""第 5 章练习参考答案：可变与不可变

运行：python exercises/solutions/ch05_mutability_solutions.py

第 5 章正文 5.11 节“先预测”题答案：
1. [1, 2, 3]
2. (1, 2)
3. 10
4. [1, 4]
5. [1]
6. [[1, 0], [1, 0]]
7. {(1, 2): 'A'}
"""

import copy
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def alias_demo():
    a = [1, 2]
    b = a
    b.append(3)
    return a


def copy_demo():
    a = [1, 2]
    b = a.copy()
    b.append(3)
    return a, b


def mutate_list(lst):
    lst.append(99)
    return lst


def rebind_list(lst):
    lst = [9, 9]
    return lst


def make_matrix(rows, cols):
    return [[0] * cols for _ in range(rows)]


def safe_append(value, acc=None):
    if acc is None:
        acc = []
    acc.append(value)
    return acc


def deep_copy_nested(data):
    return copy.deepcopy(data)


if __name__ == "__main__":
    assert alias_demo() == [1, 2, 3]

    a, b = copy_demo()
    assert a == [1, 2]
    assert b == [1, 2, 3]
    assert a is not b

    data = [1, 2]
    result = mutate_list(data)
    assert data == [1, 2, 99]
    assert result is data

    data = [1, 2]
    result = rebind_list(data)
    assert data == [1, 2]
    assert result == [9, 9]

    matrix = make_matrix(3, 2)
    assert matrix == [[0, 0], [0, 0], [0, 0]]
    matrix[0][0] = 1
    assert matrix[1][0] == 0
    assert len({id(row) for row in matrix}) == 3

    assert safe_append(1) == [1]
    assert safe_append(2) == [2]

    base = [0]
    result = safe_append(9, base)
    assert base == [0, 9]
    assert result is base

    original = {"scores": [90, 85], "tags": ["a"]}
    copied = deep_copy_nested(original)
    copied["scores"].append(100)
    copied["tags"].append("b")
    assert original == {"scores": [90, 85], "tags": ["a"]}
    assert copied == {"scores": [90, 85, 100], "tags": ["a", "b"]}

    print("第 5 章练习全部通过")
