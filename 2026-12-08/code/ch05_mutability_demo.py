"""第 5 章配套示例：可变对象、不可变对象、别名、拷贝与函数参数。

运行：python code/ch05_mutability_demo.py
"""

import copy
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# ---------- 1. 别名：b = a 不复制 ----------
print("== 别名 ==")
a = [1, 2]
b = a
print("a 和 b 是同一对象:", a is b)
b.append(3)
print("b.append 后 a:", a)
print()

# ---------- 2. 整数：+= 产生新对象 ----------
print("== 整数 ==")
x = 10
old_id = id(x)
x += 1
print("x:", x)
print("x += 1 后 id 变了:", id(x) != old_id)
print()

# ---------- 3. 列表：+= 与 + 的区别 ----------
print("== 列表的 += 与 + ==")
a = [1, 2]
b = a
a += [3]
print("a += [3] 后 a:", a, "b:", b)
print("a 和 b 仍是同一对象:", a is b)

a = [1, 2]
b = a
a = a + [3]
print("a = a + [3] 后 a:", a, "b:", b)
print("a 和 b 还是同一对象:", a is b)
print()

# ---------- 4. 元组与字符串：重新绑定 ----------
print("== 元组与字符串 ==")
t1 = (1, 2)
t2 = t1
t1 += (3,)
print("t1:", t1, "t2:", t2)

s1 = "hello"
s2 = s1
s1 += " world"
print("s1:", s1, "s2:", s2)
print()

# ---------- 5. 函数参数：原地修改 vs 重新绑定 ----------
def add_item(lst):
    lst.append(4)


def replace(lst):
    lst = [9, 9]
    lst.append(10)


print("== 函数参数 ==")
nums = [1, 2, 3]
add_item(nums)
print("函数内修改后 nums:", nums)

nums = [1, 2, 3]
replace(nums)
print("函数内重新赋值后 nums:", nums)
print()

# ---------- 6. 可变默认参数 ----------
def add_bad(value, acc=[]):
    acc.append(value)
    return acc


def add_good(value, acc=None):
    if acc is None:
        acc = []
    acc.append(value)
    return acc


print("== 默认参数 ==")
bad_first = add_bad(1).copy()
bad_second = add_bad(2).copy()
print("add_bad 两次调用:", bad_first, bad_second)

print("add_good 两次调用:", add_good(1), add_good(2))
print()

# ---------- 7. 浅拷贝与深拷贝 ----------
print("== 浅拷贝 ==")
a = [[1, 2], [3, 4]]
b = a.copy()
b[0].append(99)
print("浅拷贝后 a:", a)
print("浅拷贝后 b:", b)

print("== 深拷贝 ==")
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0].append(99)
print("深拷贝后 a:", a)
print("深拷贝后 b:", b)
print()

# ---------- 8. 嵌套列表的创建 ----------
print("== 矩阵 ==")
shared = [[0] * 3] * 3
shared[0][0] = 1
print("共享行的矩阵:", shared)

independent = [[0] * 3 for _ in range(3)]
independent[0][0] = 1
print("独立行的矩阵:", independent)
print()

# ---------- 9. 哈希与字典键 ----------
print("== 字典键 ==")
locations = {(1, 2): "A", (3, 4): "B"}
print("元组作键:", locations)

try:
    locations[[1, 2]] = "C"
except TypeError as e:
    print("列表不能作键:", e)
