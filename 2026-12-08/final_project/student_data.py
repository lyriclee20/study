"""期末项目：学生成绩分析（在这里写你的代码）

运行：
    python student_data.py

自动验收：
    python test_student_data.py

任务说明：
    任务说明.md
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def build_students():
    """返回 6 名学生，每人一个字典：name、age、score。

    顺序和内容见 任务说明.md。
    """
    # TODO: 创建并返回列表套字典
    return []


def filter_high_scores(students, threshold=80):
    """返回成绩严格大于 threshold 的学生列表（新列表，不修改原列表）。"""
    # TODO
    return []


def average_score(students):
    """返回平均成绩；空列表返回 0.0。"""
    # TODO
    return 0.0


def top_student(students):
    """返回 (姓名, 分数)；空列表返回 None。"""
    # TODO
    return None


def unique_names(students):
    """返回学生姓名的集合（set），自动去重。"""
    # TODO
    return set()


def analyze(students, threshold=80):
    """返回汇总字典：count、average、top、above、unique_names。"""
    # TODO: 调用上面写好的函数
    return {}


def print_report(students):
    """打印学生成绩报告；没有数据时打印“暂无学生数据”。"""
    # TODO
    pass


def main():
    students = build_students()
    print_report(students)


if __name__ == "__main__":
    main()
