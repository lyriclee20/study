"""第 1 章练习：列表

先自己完成 6 个函数，再运行：
    python exercises/ch01_list_exercises.py

全部通过后会打印“第 1 章练习全部通过”。
参考答案：exercises/solutions/ch01_list_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def first_last(items):
    """返回 [第一个元素, 最后一个元素]；空列表返回 []。"""
    # TODO: 用索引完成
    if not items:
        return []
    return [items[0], items[-1]]
    pass


def middle_three(items):
    """返回长度为 3 的中间切片。

    保证 items 长度为奇数且至少为 3。
    例如 [1, 2, 3, 4, 5] -> [2, 3, 4]
    """
    # TODO: 用切片完成
    return items[len(items)//2 - 1 : len(items)//2 + 2]
    pass


def build_scores():
    """按下面的步骤操作，返回最终列表。

    1. 创建 [78, 92, 85]
    2. 末尾追加 100
    3. 在开头插入 60
    4. 删除值 85
    5. 把索引 1 的元素改成 80
    """
    # TODO
    data = [78, 92, 85]
    data.append(100)
    data.insert(0,60)
    data.remove(85)
    data[1]=80
    return data
    pass


def top_two(scores):
    """返回最高的两个分数，按从高到低排列；不要修改原列表。"""
    # TODO: 用 sorted，不要用 sort
    data = sorted(scores)[::-1]
    return data[:2]
    pass


def average(scores):
    """返回平均分；空列表返回 0.0。"""
    # TODO
    if not scores:
        return 0.0
    return sum(scores)/len(scores)
    pass


def remove_all(items, value):
    """原地删除 items 中所有等于 value 的元素，并返回 items。"""
    # TODO: 注意一边遍历一边删除的坑
    for item in items:
        if item == value:
            items.remove(item)
    return items
    pass


if __name__ == "__main__":
    assert first_last([10, 20, 30]) == [10, 30], "第 1 题：普通列表"
    assert first_last([]) == [], "第 1 题：空列表"
    assert first_last(["a"]) == ["a", "a"], "第 1 题：单元素"

    assert middle_three([1, 2, 3, 4, 5]) == [2, 3, 4], "第 2 题"
    assert middle_three([10, 20, 30]) == [10, 20, 30], "第 2 题：长度 3"

    assert build_scores() == [60, 80, 92, 100], "第 3 题"

    data = [70, 95, 88]
    assert top_two(data) == [95, 88], "第 4 题"
    assert data == [70, 95, 88], "第 4 题：不能修改原列表"

    assert average([80, 90, 100]) == 90.0, "第 5 题"
    assert average([]) == 0.0, "第 5 题：空列表"

    data = [1, 2, 1, 3, 1]
    result = remove_all(data, 1)
    assert result == [2, 3], "第 6 题：返回值"
    assert data == [2, 3], "第 6 题：应原地修改"
    assert result is data, "第 6 题：应返回原列表"

    print("第 1 章练习全部通过")
