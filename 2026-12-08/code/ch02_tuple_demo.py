"""第 2 章配套示例：元组的创建、解包、不可变性与常见用法。

运行：python code/ch02_tuple_demo.py
"""

import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# ---------- 1. 创建 ----------
student = ("小明", 18, 92)
point = 3, 5
single = (42,)
empty = ()

print("== 创建 ==")
print("student:", student)
print("point:", point)
print("single:", single, "类型:", type(single).__name__)
print("empty:", empty)
print("(42) 的类型:", type((42)).__name__)
print()

# ---------- 2. 索引与切片 ----------
print("== 索引与切片 ==")
print("姓名:", student[0])
print("切片 student[1:]:", student[1:])
print("反转:", student[::-1])
print()

# ---------- 3. 解包 ----------
print("== 解包 ==")
name, age, score = student
print(f"姓名: {name}, 年龄: {age}, 成绩: {score}")

first, *middle, last = (1, 2, 3, 4, 5)
print("first:", first, "middle:", middle, "last:", last)
print()

# ---------- 4. 函数返回多个值 ----------
def min_max(numbers):
    return min(numbers), max(numbers)


low, high = min_max([7, 2, 9, 4])
print("== 多返回值 ==")
print("最低分:", low, "最高分:", high)
print("返回值类型:", type(min_max([7, 2, 9, 4])).__name__)
print()

# ---------- 5. 交换 ----------
a, b = 1, 2
a, b = b, a
print("== 交换 ==")
print(f"交换后: a={a}, b={b}")
print()

# ---------- 6. 不可变的边界 ----------
print("== 不可变的边界 ==")
t = (1, [2, 3])
t[1].append(4)
print("修改内部列表后:", t)

try:
    t[1] = [9]
except TypeError as e:
    print("替换元组元素会报错:", e)

try:
    hash((1, [2, 3]))
except TypeError as e:
    print("含列表的元组不可哈希:", e)
