"""期末项目参考答案：学生成绩分析

运行：
    python student_data_solution.py

验收：
    python test_student_data.py solution
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def build_students():
    return [
        {"name": "小明", "age": 18, "score": 92},
        {"name": "小红", "age": 19, "score": 85},
        {"name": "小刚", "age": 17, "score": 78},
        {"name": "小美", "age": 18, "score": 96},
        {"name": "小强", "age": 19, "score": 80},
        {"name": "小丽", "age": 18, "score": 88},
    ]


def filter_high_scores(students, threshold=80):
    return [s for s in students if s["score"] > threshold]


def average_score(students):
    if not students:
        return 0.0
    return sum(s["score"] for s in students) / len(students)


def top_student(students):
    if not students:
        return None
    best = max(students, key=lambda s: s["score"])
    return (best["name"], best["score"])


def unique_names(students):
    return {s["name"] for s in students}


def analyze(students, threshold=80):
    return {
        "count": len(students),
        "average": round(average_score(students), 2),
        "top": top_student(students),
        "above": [s["name"] for s in filter_high_scores(students, threshold)],
        "unique_names": len(unique_names(students)),
    }


def print_report(students):
    if not students:
        print("暂无学生数据")
        return

    print("===== 学生成绩报告 =====")
    print(f"学生人数: {len(students)}")
    print(f"姓名去重后: {len(unique_names(students))} 人")
    print(f"平均成绩: {average_score(students):.2f}")
    print()

    print("成绩大于 80 的学生:")
    for s in filter_high_scores(students):
        print(f"  - {s['name']}: {s['score']}")

    top = top_student(students)
    if top is not None:
        print()
        print(f"最高分学生: {top[0]} ({top[1]} 分)")


def main():
    students = build_students()
    print_report(students)


if __name__ == "__main__":
    main()
