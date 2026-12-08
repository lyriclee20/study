"""第 4 章练习：字典

先自己完成 7 个函数，再运行：
    python exercises/ch04_dict_exercises.py

参考答案：exercises/solutions/ch04_dict_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def build_student(name, age, score):
    """返回 {'name': name, 'age': age, 'score': score}。"""
    # TODO
    return {'name' : name, 'age' : age, 'score' : score}
    pass


def get_score(student, default=0):
    """安全地取 'score'，不存在时返回 default。"""
    # TODO
    if student.get('score'):
        return student['score']
    return default
    pass


def bump_score(student, delta):
    """把 student 的 score 增加 delta，原地修改并返回 student。"""
    # TODO
    student['score'] += delta
    return student
    pass


def count_words(words):
    """统计每个单词出现的次数，返回字典。"""
    # TODO: counts.get(word, 0) + 1
    # dict = dict.fromkeys(words, 0)
    dict = {}
    for word in words:
        if word in dict:
            dict[word] += 1
        else:
            dict[word] = 1
    return dict
    pass


def invert(d):
    """交换键和值（假设值不重复），返回新字典。"""
    # TODO: 遍历 d.items()
    new_dict = {}
    for key, value in d.items():
        new_dict[value] = key
    return new_dict
    pass


def students_above(students, threshold=80):
    """返回成绩严格大于 threshold 的学生姓名列表，保持原顺序。"""
    # TODO
    good_students = []
    for student in students:
        if student['score'] > threshold:
            good_students.append(student['name'])
    return good_students
    pass


def sort_by_score(students):
    """返回按 score 从高到低排序的新列表，不修改原列表。"""
    # TODO: sorted + key
    sorted_students = sorted(students, key=get_score, reverse=True)
    return sorted_students
    pass


if __name__ == "__main__":
    assert build_student("小明", 18, 92) == {
        "name": "小明",
        "age": 18,
        "score": 92,
    }, "第 1 题"

    assert get_score({"name": "小明", "score": 92}) == 92, "第 2 题"
    assert get_score({"name": "小明"}) == 0, "第 2 题：默认值"
    assert get_score({"name": "小明"}, 60) == 60, "第 2 题：自定义默认值"

    s = {"name": "小明", "score": 80}
    result = bump_score(s, 5)
    assert s["score"] == 85, "第 3 题：应原地修改"
    assert result is s, "第 3 题：应返回原字典"

    assert count_words(["a", "b", "a"]) == {"a": 2, "b": 1}, "第 4 题"

    assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}, "第 5 题"

    students = [
        {"name": "小明", "score": 92},
        {"name": "小红", "score": 85},
        {"name": "小刚", "score": 78},
        {"name": "小强", "score": 80},
    ]
    assert students_above(students) == ["小明", "小红"], "第 6 题：严格大于 80"
    assert students_above(students, 90) == ["小明"], "第 6 题：阈值 90"

    data = [
        {"name": "小明", "score": 92},
        {"name": "小红", "score": 85},
        {"name": "小美", "score": 96},
    ]
    ranked = sort_by_score(data)
    assert [s["name"] for s in ranked] == ["小美", "小明", "小红"], "第 7 题"
    assert [s["name"] for s in data] == ["小明", "小红", "小美"], "第 7 题：不能修改原列表"

    print("第 4 章练习全部通过")
