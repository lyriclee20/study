"""期末项目自动验收脚本

用法：
    python test_student_data.py             # 验收 student_data.py
    python test_student_data.py solution    # 验收参考实现 student_data_solution.py
"""

import importlib
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).resolve().parent))

EXPECTED = [
    {"name": "小明", "age": 18, "score": 92},
    {"name": "小红", "age": 19, "score": 85},
    {"name": "小刚", "age": 17, "score": 78},
    {"name": "小美", "age": 18, "score": 96},
    {"name": "小强", "age": 19, "score": 80},
    {"name": "小丽", "age": 18, "score": 88},
]

passed = 0
failed = []


def check(label, func):
    global passed
    try:
        func()
    except Exception as exc:  # noqa: BLE001 - 验收脚本需要展示任意失败
        failed.append(label)
        print(f"[失败] {label}")
        print(f"       {type(exc).__name__}: {exc}")
    else:
        passed += 1
        print(f"[通过] {label}")


def main():
    module_name = "student_data_solution" if len(sys.argv) > 1 and sys.argv[1] == "solution" else "student_data"

    try:
        mod = importlib.import_module(module_name)
    except Exception as exc:  # noqa: BLE001
        print(f"无法导入 {module_name}.py：{type(exc).__name__}: {exc}")
        return 1

    print(f"验收对象：{module_name}.py")
    print("-" * 42)

    # 1. 数据创建
    def test_build():
        students = mod.build_students()
        assert isinstance(students, list), "build_students() 应返回列表"
        assert len(students) == 6, f"应有 6 名学生，实际 {len(students)} 名"
        assert students == EXPECTED, "学生数据、字段或顺序与任务说明不一致"

    # 2. 筛选
    def test_filter():
        students = mod.build_students()
        high = mod.filter_high_scores(students)
        names = [s["name"] for s in high]
        assert names == ["小明", "小红", "小美", "小丽"], f"大于 80 的学生应为 4 人，实际：{names}"
        assert high is not students, "应返回新列表，而不是原列表"
        assert len(students) == 6, "不能修改原列表"
        assert all(s["score"] > 80 for s in high), "结果中不能包含 80 分"

        top_names = [s["name"] for s in mod.filter_high_scores(students, 90)]
        assert top_names == ["小明", "小美"], f"阈值 90 时结果不对：{top_names}"

    # 3. 平均分
    def test_average():
        students = mod.build_students()
        assert mod.average_score(students) == 86.5, "平均分应为 86.5"
        assert mod.average_score([]) == 0.0, "空列表平均分应为 0.0"

    # 4. 最高分
    def test_top():
        students = mod.build_students()
        assert mod.top_student(students) == ("小美", 96), "最高分应为 ('小美', 96)"
        assert mod.top_student([]) is None, "空列表应返回 None"

    # 5. 姓名集合
    def test_unique():
        students = mod.build_students()
        names = mod.unique_names(students)
        assert isinstance(names, set), "unique_names() 应返回 set"
        assert names == {"小明", "小红", "小刚", "小美", "小强", "小丽"}, "姓名集合不正确"

        duplicated = students + [{"name": "小明", "age": 18, "score": 100}]
        assert mod.unique_names(duplicated) == names, "有重名时集合应自动去重"

    # 6. 汇总
    def test_analyze():
        students = mod.build_students()
        result = mod.analyze(students)

        assert isinstance(result, dict), "analyze() 应返回字典"
        assert result["count"] == 6, "count 应为 6"
        assert result["average"] == 86.5, "average 应为 86.5"
        assert result["top"] == ("小美", 96), "top 应为 ('小美', 96)"
        assert result["above"] == ["小明", "小红", "小美", "小丽"], "above 姓名列表不正确"
        assert result["unique_names"] == 6, "unique_names 应为 6"

    # 7. 报告
    def test_report():
        students = mod.build_students()
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            mod.print_report(students)
        text = buffer.getvalue()

        assert "86.50" in text, "报告中的平均分应保留两位小数（86.50）"
        for name in ["小明", "小红", "小美", "小丽"]:
            assert name in text, f"报告中缺少 {name}"
        assert "小美" in text and "96" in text, "报告中缺少最高分信息"

        empty_buffer = io.StringIO()
        with redirect_stdout(empty_buffer):
            mod.print_report([])
        assert "暂无" in empty_buffer.getvalue(), "空数据时应打印“暂无学生数据”"

    check("1. 学生数据", test_build)
    check("2. 筛选大于 80 分", test_filter)
    check("3. 计算平均分", test_average)
    check("4. 找出最高分", test_top)
    check("5. 姓名集合去重", test_unique)
    check("6. 汇总分析", test_analyze)
    check("7. 打印报告", test_report)

    print("-" * 42)
    if failed:
        print(f"未通过 {len(failed)} 项：{', '.join(failed)}")
        print("修改后重新运行：python test_student_data.py")
        return 1

    print(f"全部验收通过（{passed}/7）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
