"""第 4 章练习参考答案：字典

运行：python exercises/solutions/ch04_dict_solutions.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def build_student(name, age, score):
    return {"name": name, "age": age, "score": score}


def get_score(student, default=0):
    return student.get("score", default)


def bump_score(student, delta):
    student["score"] = student.get("score", 0) + delta
    return student


def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def invert(d):
    return {value: key for key, value in d.items()}


def students_above(students, threshold=80):
    return [s["name"] for s in students if s["score"] > threshold]


def sort_by_score(students):
    return sorted(students, key=lambda s: s["score"], reverse=True)


if __name__ == "__main__":
    assert build_student("小明", 18, 92) == {
        "name": "小明",
        "age": 18,
        "score": 92,
    }

    assert get_score({"name": "小明", "score": 92}) == 92
    assert get_score({"name": "小明"}) == 0
    assert get_score({"name": "小明"}, 60) == 60

    s = {"name": "小明", "score": 80}
    result = bump_score(s, 5)
    assert s["score"] == 85
    assert result is s

    assert count_words(["a", "b", "a"]) == {"a": 2, "b": 1}

    assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    students = [
        {"name": "小明", "score": 92},
        {"name": "小红", "score": 85},
        {"name": "小刚", "score": 78},
        {"name": "小强", "score": 80},
    ]
    assert students_above(students) == ["小明", "小红"]
    assert students_above(students, 90) == ["小明"]

    data = [
        {"name": "小明", "score": 92},
        {"name": "小红", "score": 85},
        {"name": "小美", "score": 96},
    ]
    ranked = sort_by_score(data)
    assert [s["name"] for s in ranked] == ["小美", "小明", "小红"]
    assert [s["name"] for s in data] == ["小明", "小红", "小美"]

    print("第 4 章练习全部通过")
