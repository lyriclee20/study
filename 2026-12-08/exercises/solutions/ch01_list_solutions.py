"""第 1 章练习参考答案：列表

运行：python exercises/solutions/ch01_list_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def first_last(items):
    if not items:
        return []
    return [items[0], items[-1]]


def middle_three(items):
    mid = len(items) // 2
    return items[mid - 1:mid + 2]


def build_scores():
    scores = [78, 92, 85]
    scores.append(100)
    scores.insert(0, 60)
    scores.remove(85)
    scores[1] = 80
    return scores


def top_two(scores):
    return sorted(scores, reverse=True)[:2]


def average(scores):
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


def remove_all(items, value):
    # 反复删除“第一个等于 value 的元素”，直到删干净
    while value in items:
        items.remove(value)
    return items


if __name__ == "__main__":
    assert first_last([10, 20, 30]) == [10, 30]
    assert first_last([]) == []
    assert first_last(["a"]) == ["a", "a"]

    assert middle_three([1, 2, 3, 4, 5]) == [2, 3, 4]
    assert middle_three([10, 20, 30]) == [10, 20, 30]

    assert build_scores() == [60, 80, 92, 100]

    data = [70, 95, 88]
    assert top_two(data) == [95, 88]
    assert data == [70, 95, 88]

    assert average([80, 90, 100]) == 90.0
    assert average([]) == 0.0

    data = [1, 2, 1, 3, 1]
    result = remove_all(data, 1)
    assert result == [2, 3]
    assert data == [2, 3]
    assert result is data

    print("第 1 章练习全部通过")
