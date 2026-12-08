"""第 4 章配套示例：字典的创建、取值、增改、遍历与嵌套。

运行：python code/ch04_dict_demo.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# ---------- 1. 创建与取值 ----------
student = {"name": "小明", "age": 18, "score": 92}

print("== 创建与取值 ==")
print("student:", student)
print("姓名:", student["name"])
print("不存在的键 get 结果:", student.get("phone"))
print("带默认值:", student.get("phone", "未填写"))
print("name 是否存在:", "name" in student)
print()

# ---------- 2. 修改与新增 ----------
student["age"] = 19
student.update({"score": 95, "city": "北京"})

print("== 修改与新增 ==")
print("更新后:", student)
print("所有键:", list(student.keys()))
print("所有值:", list(student.values()))
print()

# ---------- 3. setdefault ----------
profile = {"name": "小红"}
city = profile.setdefault("city", "上海")
name = profile.setdefault("name", "无名")
print("== setdefault ==")
print("返回的 city:", city)
print("已存在的 name 不被覆盖:", name)
print("profile:", profile)
print()

# ---------- 4. 删除 ----------
temp = {"a": 1, "b": 2, "c": 3}
removed = temp.pop("b")
last_item = temp.popitem()
print("== 删除 ==")
print("pop 的值:", removed)
print("popitem 的键值对:", last_item)
print("剩余:", temp)
print()

# ---------- 5. 按值排序 ----------
scores = {"小明": 92, "小红": 85, "小美": 96}
ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)

print("== 按值排序 ==")
print("按成绩排序:", ranked)
print()

# ---------- 6. 计数 ----------
words = ["apple", "banana", "apple", "apple"]
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

print("== 计数 ==")
print("单词计数:", counts)
print()

# ---------- 7. 列表套字典 ----------
students = [
    {"name": "小明", "age": 18, "score": 92},
    {"name": "小红", "age": 19, "score": 85},
    {"name": "小美", "age": 18, "score": 96},
]

print("== 列表套字典 ==")
for s in students:
    print(f"{s['name']}：{s['score']} 分")

print("第二个学生的成绩:", students[1]["score"])
print()

# ---------- 8. 分组 ----------
groups = {}
for s in students:
    level = "优秀" if s["score"] >= 90 else "良好"
    groups.setdefault(level, []).append(s["name"])

print("== 分组 ==")
print("分组:", groups)
