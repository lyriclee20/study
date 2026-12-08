"""第 1 章配套示例：列表的创建、索引、切片、增删改查。

运行：python code/ch01_list_demo.py
"""

import sys

# 让 Windows 终端稳定显示中文（若仍乱码，先执行 chcp 65001）
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# ---------- 1. 创建 ----------
scores = [90, 85, 77, 92]
names = list(("小明", "小红", "小刚"))
numbers = list(range(1, 6))
matrix = [[1, 2, 3], [4, 5, 6]]

print("== 创建 ==")
print("scores:", scores)
print("names:", names)
print("numbers:", numbers)
print("matrix:", matrix)
print()

# ---------- 2. 索引 ----------
print("== 索引 ==")
print("第一个:", scores[0])
print("最后一个:", scores[-1])
print("matrix[1][2]:", matrix[1][2])
print()

# ---------- 3. 切片 ----------
print("== 切片 ==")
print("原列表:", scores)
print("前三个:", scores[:3])
print("索引 1~2:", scores[1:3])
print("反转:", scores[::-1])
print("越界切片:", scores[10:20])
print()

# ---------- 4. 增删改查 ----------
print("== 增删改查 ==")
scores.append(88)          # 末尾追加
scores.insert(1, 60)       # 索引 1 处插入
scores.remove(77)          # 按值删除
scores[2] = 95             # 按下标修改

print("增删改后:", scores)
print("长度:", len(scores))
print("是否包含 90:", 90 in scores)
print("90 的下标:", scores.index(90))
print("最高分:", max(scores))
print("平均分:", round(sum(scores) / len(scores), 2))
print()

# ---------- 5. 排序 ----------
print("== 排序 ==")
nums = [3, 1, 4, 2]

nums.sort()                       # 原地排序，返回 None
print("sort 后:", nums)

new_nums = sorted(nums, reverse=True)
print("sorted 新列表:", new_nums)
print("原列表仍是:", nums)
print()

# ---------- 6. 遍历 ----------
print("== 遍历 ==")
for i, score in enumerate(scores):
    print(f"第 {i} 个: {score}")
