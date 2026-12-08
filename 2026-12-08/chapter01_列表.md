# 第 1 章　列表：一排有顺序、可修改的数据

> 本章目标：能熟练创建列表，用下标和切片取数据，并完成增、删、改、查。
>
> 配套代码：[code/ch01_list_demo.py](code/ch01_list_demo.py)　练习：[exercises/ch01_list_exercises.py](exercises/ch01_list_exercises.py)

---

## 1.1 先建立画面：列表像一排带编号的格子

```text
索引：   0     1     2     3
      +-----+-----+-----+-----+
      | 90  | 85  | 77  | 92  |
      +-----+-----+-----+-----+
负索引： -4    -3    -2    -1
```

- 有顺序：谁在前、谁在后是确定的。
- 可修改：格子里的值可以换，格子可以增删。
- 元素类型可以不同：`["小明", 18, 92.5]` 也合法。

---

## 1.2 创建列表

### 字面量

```python
scores = [90, 85, 77, 92]
names = ["小明", "小红", "小刚"]
mixed = ["小明", 18, 92.5]       # 类型可以混合
matrix = [[1, 2], [3, 4]]        # 嵌套列表
empty = []                       # 空列表
```

### 用 `list()` 转换

```python
letters = list("abc")            # ['a', 'b', 'c']
numbers = list(range(1, 6))      # [1, 2, 3, 4, 5]
from_tuple = list((1, 2, 3))     # [1, 2, 3]
```

### 用列表推导式快速生成（先认识，后面会常用）

```python
squares = [x * x for x in range(1, 6)]   # [1, 4, 9, 16, 25]
```

> 记忆点：`[]` 表示列表；`list()` 可以把字符串、range、元组等“可迭代对象”转成列表。

---

## 1.3 索引：按位置取一个元素

Python 下标从 **0** 开始。

```python
scores = [90, 85, 77, 92]

print(scores[0])    # 90
print(scores[2])    # 77
print(scores[-1])   # 92，最后一个
print(scores[-2])   # 77，倒数第二个
```

嵌套列表要一层一层取：

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[0])      # [1, 2, 3]
print(matrix[1][2])   # 6
```

越界会报 `IndexError`：

```python
scores = [90, 85, 77]
print(scores[3])      # IndexError: list index out of range
```

> 小技巧：`scores[-1]` 比 `scores[len(scores) - 1]` 更简洁，也更安全地表达“最后一个”。

---

## 1.4 切片：按范围取一段

语法：

```text
列表[start:stop:step]
```

规则：**包含 start，不包含 stop**（左闭右开）；三个部分都可以省略。

```python
scores = [90, 85, 77, 92, 88]

print(scores[1:3])     # [85, 77]      从索引 1 到 2
print(scores[:2])      # [90, 85]      开头到索引 1
print(scores[2:])      # [77, 92, 88]  索引 2 到结尾
print(scores[:])       # [90, 85, 77, 92, 88]，整份浅拷贝
print(scores[::2])     # [90, 77, 88]  隔一个取一个
print(scores[::-1])    # [88, 92, 77, 85, 90]，反转
print(scores[10:20])   # []            越界不报错，返回空列表
```

再看一个帮助理解的例子：

```python
s = ["a", "b", "c", "d", "e"]
#    0    1    2    3    4
#   0    1    2    3    4    5   ← 切片边界
print(s[1:4])   # ['b', 'c', 'd']
print(s[-3:-1]) # ['c', 'd']
```

常见用途：

| 目的 | 写法 |
|---|---|
| 前 3 个 | `items[:3]` |
| 后 3 个 | `items[-3:]` |
| 去掉第一个 | `items[1:]` |
| 去掉最后一个 | `items[:-1]` |
| 复制一份 | `items[:]` |
| 反转 | `items[::-1]` |

> 注意：切片得到的是**新列表**（浅拷贝）。切片不会修改原列表。

---

## 1.5 增、删、改、查

先记住一句话：**列表的方法大多“原地修改”，并且通常返回 `None`。**

### 增

```python
scores = [90, 85]

scores.append(77)          # 末尾追加一个
scores.insert(1, 88)       # 在索引 1 处插入，原元素后移
scores.extend([70, 75])    # 末尾追加多个
scores += [60]             # 等价于 extend，但写法更短

print(scores)  # [90, 88, 85, 77, 70, 75, 60]
```

| 方法 | 作用 | 返回 |
|---|---|---|
| `append(x)` | 末尾加一个元素 | `None` |
| `insert(i, x)` | 在索引 `i` 前插入 | `None` |
| `extend(iterable)` | 末尾批量追加 | `None` |
| `+` | 拼接成新列表 | 新列表 |

### 删

```python
scores = [90, 88, 85, 77, 70]

scores.pop()        # 删除并返回最后一个：70
scores.pop(0)       # 删除并返回索引 0：90
scores.remove(85)   # 按“值”删除第一个 85，返回 None
del scores[1]       # 按索引删除
scores.clear()      # 清空
```

| 写法 | 按什么删 | 找不到时 |
|---|---|---|
| `pop()` / `pop(i)` | 索引（默认最后一个） | `IndexError` |
| `remove(x)` | 值（只删第一个） | `ValueError` |
| `del lst[i]` | 索引 | `IndexError` |
| `clear()` | 全部 | — |

### 改

```python
scores = [90, 85, 77]

scores[0] = 95              # 改一个
scores[1:3] = [80, 81, 82]  # 用切片一次替换一段
print(scores)               # [95, 80, 81, 82]
```

切片赋值很灵活，但初学阶段优先掌握“按下标改一个”。

### 查

```python
scores = [90, 85, 77, 85]

print(len(scores))          # 4
print(85 in scores)         # True
print(scores.index(85))     # 1，第一次出现的下标
print(scores.count(85))     # 2
print(max(scores), min(scores), sum(scores))  # 90 77 337
```

遍历：

```python
for score in scores:
    print(score)

for i, score in enumerate(scores):
    print(i, score)
```

---

## 1.6 排序和常用操作

### `sort()` 与 `sorted()` 的区别

```python
scores = [90, 85, 77]

scores.sort()                 # 原地排序，返回 None
print(scores)                 # [77, 85, 90]

new_scores = sorted(scores, reverse=True)  # 返回新列表
print(new_scores)             # [90, 85, 77]
print(scores)                 # [77, 85, 90]，原列表没变
```

> 高频错误：`scores = scores.sort()`。这样 `scores` 会变成 `None`，因为 `sort()` 没有返回值。

### 反转

```python
nums = [1, 2, 3]
nums.reverse()        # 原地反转
print(nums)           # [3, 2, 1]
print(nums[::-1])     # [1, 2, 3]，新列表
```

### 求和、最值、平均值

```python
scores = [90, 85, 77]
total = sum(scores)
average = total / len(scores)
print(total, average)   # 252 84.0
```

---

## 1.7 完整示例

运行 [code/ch01_list_demo.py](code/ch01_list_demo.py)，核心片段如下：

```python
scores = [90, 85, 77, 92]

print("原列表:", scores)
print("第一个:", scores[0], "最后一个:", scores[-1])
print("前三个:", scores[:3])
print("反转:", scores[::-1])

scores.append(88)
scores.insert(1, 60)
scores.remove(77)
scores[2] = 95

print("增删改后:", scores)
print("最高分:", max(scores))
print("平均分:", round(sum(scores) / len(scores), 2))
```

预期输出：

```text
原列表: [90, 85, 77, 92]
第一个: 90 最后一个: 92
前三个: [90, 85, 77]
反转: [92, 77, 85, 90]
增删改后: [90, 60, 95, 92, 88]
最高分: 95
平均分: 85.0
```

---

## 1.8 四个常见坑

### 坑 1：把返回值当成修改后的列表

```python
nums = [3, 1, 2]
nums = nums.sort()
print(nums)        # None
```

正确写法：`nums.sort()` 后直接使用 `nums`，或 `nums = sorted(nums)`。

### 坑 2：`remove()` 按值删，`pop()` 按下标删

```python
nums = [10, 20, 30]
nums.remove(20)    # 删除值 20
nums.pop(1)        # 删除下标 1（此时是 30）
```

### 坑 3：一边遍历一边删除，会漏元素

```python
nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)        # [1, 3]，这个例子里碰巧对了
```

但换一个数据就可能出错：

```python
nums = [2, 4, 6]
for n in nums:
    nums.remove(n)
print(nums)        # [4]：删 2 后列表前移，4 被跳过
```

安全做法：遍历副本，或生成新列表：

```python
nums = [n for n in nums if n % 2 != 0]
```

### 坑 4：以为 `b = a` 是复制

```python
a = [1, 2]
b = a
b.append(3)
print(a)    # [1, 2, 3]
```

`b = a` 只是给同一个列表起了第二个名字。真要复制用 `b = a[:]` 或 `b = a.copy()`。第 5 章会详细解释。

---

## 1.9 随堂练习

打开 [exercises/ch01_list_exercises.py](exercises/ch01_list_exercises.py)，完成 6 个函数后运行。参考答案在 [exercises/solutions/ch01_list_solutions.py](exercises/solutions/ch01_list_solutions.py)，建议做完再看。

| 题号 | 任务 | 练什么 |
|---|---|---|
| 1 | `first_last(items)` 返回首尾元素组成的新列表；空列表返回 `[]` | 索引、边界 |
| 2 | `middle_three(items)` 返回长度为 3 的中间切片（保证输入长度为奇数且 ≥3） | 切片 |
| 3 | `build_scores()` 按步骤增删改，返回 `[60, 80, 92, 100]` | append/insert/remove/赋值 |
| 4 | `top_two(scores)` 返回最高的两个分数（降序），不改变原列表 | sorted、切片 |
| 5 | `average(scores)` 返回平均分；空列表返回 `0.0` | 聚合、边界 |
| 6 | `remove_all(items, value)` 原地删除所有等于 `value` 的元素并返回列表 | 遍历删除的坑 |

示例：

```python
print(first_last([10, 20, 30]))   # [10, 30]
print(middle_three([1, 2, 3, 4, 5]))  # [2, 3, 4]
print(top_two([70, 95, 88]))      # [95, 88]
print(average([80, 90, 100]))     # 90.0
```

---

## 1.10 本章自测

合上书，能回答出来再进入下一章：

- [ ] `scores[1:4]` 包含索引 4 吗？
- [ ] `pop()` 和 `remove()` 的区别是什么？
- [ ] `sort()` 和 `sorted()` 分别返回什么？
- [ ] 为什么 `b = a` 之后改 `b`，`a` 也会变？
- [ ] 如何安全地删除列表中所有等于某个值的元素？

> 下一章：[第 2 章 元组](chapter02_元组.md)
