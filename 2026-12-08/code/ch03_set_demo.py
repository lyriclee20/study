"""第 3 章配套示例：集合的创建、去重、交并差与增删。

运行：python code/ch03_set_demo.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# ---------- 1. 创建 ----------
fruits = {"苹果", "香蕉", "苹果", "橙子"}
empty_set = set()

print("== 创建 ==")
print("fruits:", fruits)
print("空集合类型:", type(empty_set).__name__)
print("空字典类型:", type({}).__name__)
print()

# ---------- 2. 去重 ----------
nums = [1, 2, 2, 3, 3, 3]
print("== 去重 ==")
print("原始列表:", nums)
print("去重后:", set(nums))
print("保持顺序去重:", list(dict.fromkeys([3, 1, 3, 2, 1])))
print("不重复元素个数:", len(set(nums)))
print()

# ---------- 3. 成员判断 ----------
names = {"小明", "小红", "小刚"}
print("== 成员判断 ==")
print("小明在集合中:", "小明" in names)
print("小美在集合中:", "小美" in names)
print()

# ---------- 4. 集合运算 ----------
a = {1, 2, 3}
b = {3, 4, 5}

print("== 集合运算 ==")
print("a =", a)
print("b =", b)
print("并集:", a | b)
print("交集:", a & b)
print("差集 a - b:", a - b)
print("差集 b - a:", b - a)
print("对称差:", a ^ b)
print("a.union([3, 4]):", a.union([3, 4]))
print()

# ---------- 5. 子集与不相交 ----------
print("== 子集 ==")
print("{1, 2} <= {1, 2, 3}:", {1, 2} <= {1, 2, 3})
print("{1, 2} < {1, 2}:", {1, 2} < {1, 2})
print("是否不相交:", {1, 2}.isdisjoint({3, 4}))
print()

# ---------- 6. 增删 ----------
s = {1, 2}
s.add(3)
s.update([4, 5])
s.remove(3)
s.discard(100)      # 不存在也不报错
print("== 增删 ==")
print("增删后:", s)
print("pop 出:", s.pop())
print("剩余:", s)
print()

# ---------- 7. frozenset ----------
fs = frozenset([1, 2, 3])
print("== frozenset ==")
print("fs:", fs)
print("fs | {4}:", fs | {4})
print("可以作为字典键:", {fs: "组合"})
print()

# ---------- 8. 小案例：选课 ----------
python_students = {"小明", "小红", "小刚"}
math_students = {"小红", "小刚", "小美"}

print("== 选课案例 ==")
print("共同选课:", sorted(python_students & math_students))
print("只选 Python:", sorted(python_students - math_students))
print("至少选一门:", sorted(python_students | math_students))
