# 第 3 章　集合：去重、交集、并集、差集

> 本章目标：用集合解决“有哪些不同的值”“两组数据共同/不同的部分是什么”这类问题。
>
> 配套代码：[code/ch03_set_demo.py](code/ch03_set_demo.py)　练习：[exercises/ch03_set_exercises.py](exercises/ch03_set_exercises.py)

---

## 3.1 集合的三个关键词

集合 `set` 像把一堆东西倒进一个“不允许重复”的袋子：

- **不重复**：同一个值只保留一个。
- **无序**：没有“第 0 个、第 1 个”的概念，不能下标访问。
- **可变**：可以加、删元素，但元素本身必须“可哈希”（通常是不可变对象）。

```python
fruits = {"苹果", "香蕉", "苹果", "橙子"}
print(fruits)   # 只剩三个，重复的苹果被自动去掉
```

---

## 3.2 创建集合

### 字面量

```python
nums = {1, 2, 3}
names = {"小明", "小红", "小刚"}
mixed = {1, "a", 3.5}
```

### 空集合必须用 `set()`

```python
empty_set = set()
empty_dict = {}

print(type(empty_set))   # <class 'set'>
print(type(empty_dict))  # <class 'dict'>
```

> `{}` 是空字典，这是初学者最常见的混淆点之一。

### 用 `set()` 把其他数据转成集合

```python
print(set([1, 2, 2, 3]))     # {1, 2, 3}
print(set("hello"))          # {'h', 'e', 'l', 'o'}
print(set(range(4)))         # {0, 1, 2, 3}
```

字符串会被拆成单个字符；`set("hello")` 只留下 4 个不同字母。

### 集合推导式

```python
squares = {x * x for x in range(1, 6)}
print(squares)   # {1, 4, 9, 16, 25}
```

---

## 3.3 用集合去重

### 基本用法

```python
nums = [1, 2, 2, 3, 3, 3]
unique = set(nums)
print(unique)          # {1, 2, 3}
print(len(unique))     # 3
```

### 顺序会丢

集合无序，`list(set(nums))` 不保证保持原来的顺序：

```python
nums = [3, 1, 3, 2]
print(list(set(nums)))   # 可能是 [1, 2, 3]，不要依赖顺序
```

### 想“去重但保持原顺序”

用 `dict.fromkeys()`（下一章会讲字典，这里先当作工具）：

```python
nums = [3, 1, 3, 2, 1]
result = list(dict.fromkeys(nums))
print(result)      # [3, 1, 2]
```

原理：字典的键不能重复，并且会保留第一次插入的顺序。

### 去重后统计

```python
visits = ["首页", "详情", "首页", "购物车", "详情"]
print("访问次数:", len(visits))            # 5
print("不同页面:", len(set(visits)))       # 3
```

---

## 3.4 成员判断：集合的强项

```python
names = {"小明", "小红", "小刚"}

print("小明" in names)     # True
print("小美" in names)     # False
```

语法和列表一样，但集合的查找平均是 **O(1)**，列表是 **O(n)**。数据量大、需要反复判断“在不在”时，先转成集合会快很多。

> 注意：集合只能判断“这个值在不在”，不能问“第几个”。

---

## 3.5 集合运算：交、并、差、对称差

设：

```python
a = {1, 2, 3}
b = {3, 4, 5}
```

### 并集 `|`：两边所有元素

```python
print(a | b)              # {1, 2, 3, 4, 5}
print(a.union(b))         # 同上
```

### 交集 `&`：两边都有的元素

```python
print(a & b)              # {3}
print(a.intersection(b))  # 同上
```

### 差集 `-`：在 a 中但不在 b 中

```python
print(a - b)              # {1, 2}
print(b - a)              # {4, 5}
print(a.difference(b))    # {1, 2}
```

差集有方向，`a - b` 和 `b - a` 不一样。

### 对称差 `^`：只属于其中一边的元素

```python
print(a ^ b)                            # {1, 2, 4, 5}
print(a.symmetric_difference(b))        # 同上
```

也就是“并集去掉交集”。

### 一张表记住

| 运算 | 符号 | 方法 | 结果含义 |
|---|---|---|---|
| 并集 | `a \| b` | `a.union(b)` | 在 a 或 b 中 |
| 交集 | `a & b` | `a.intersection(b)` | 同时在 a 和 b 中 |
| 差集 | `a - b` | `a.difference(b)` | 在 a 中、不在 b 中 |
| 对称差 | `a ^ b` | `a.symmetric_difference(b)` | 只在其中一个中 |

### 运算符 vs 方法的一个重要区别

运算符通常要求两边都是集合；方法可以接受任意可迭代对象：

```python
a = {1, 2, 3}

print(a.union([3, 4]))    # {1, 2, 3, 4}
print(a | [3, 4])         # TypeError
```

### 多个集合一起算

```python
a = {1, 2, 3, 4}
b = {2, 3, 4, 5}
c = {3, 4, 5, 6}

print(a & b & c)          # {3, 4}
print(a.union(b, c))      # {1, 2, 3, 4, 5, 6}
```

### 子集、超集、是否不相交

```python
small = {1, 2}
big = {1, 2, 3}

print(small <= big)       # True，子集
print(small < big)        # True，真子集
print(big >= small)       # True，超集
print({1, 2} <= {1, 2})   # True
print({1, 2} < {1, 2})    # False
print({1, 2}.isdisjoint({3, 4}))  # True，没有交集
```

---

## 3.6 增删元素

```python
s = {1, 2}

s.add(3)          # 加一个
s.update([4, 5])  # 加多个
print(s)          # {1, 2, 3, 4, 5}

s.remove(3)       # 删除，不存在会 KeyError
s.discard(100)    # 删除，不存在也不报错
print(s)          # {1, 2, 4, 5}

x = s.pop()       # 删除并返回任意一个元素
print(x)          # 不确定是哪一个

s.clear()         # 清空
```

| 操作 | 作用 | 元素不存在时 |
|---|---|---|
| `add(x)` | 加一个 | — |
| `update(iterable)` | 批量加 | — |
| `remove(x)` | 删指定值 | `KeyError` |
| `discard(x)` | 删指定值 | 不报错 |
| `pop()` | 删任意一个并返回 | 空集合时 `KeyError` |
| `clear()` | 清空 | — |

### 原地更新

```python
a = {1, 2, 3}
b = {3, 4}

a |= b        # 等价于 a.update(b)
print(a)      # {1, 2, 3, 4}

a &= {2, 3, 4}   # 只保留交集
print(a)         # {2, 3, 4}
```

对应的原地方法还有 `intersection_update`、`difference_update`、`symmetric_difference_update`。

---

## 3.7 `frozenset`：不可变的集合

普通集合可变，因此不能放进另一个集合，也不能做字典键：

```python
s = {1, 2}
# {{1, 2}}        # TypeError: unhashable type: 'set'
```

`frozenset` 是不可变版本，可哈希：

```python
fs = frozenset([1, 2, 3])
print(fs)                 # frozenset({1, 2, 3})
print(fs | {4})           # frozenset({1, 2, 3, 4})

grid = {frozenset([1, 2]): "A"}   # 可以作为字典键
```

初学阶段知道有这个东西即可，遇到“集合不能当键”时再回来查。

---

## 3.8 完整示例

运行 [code/ch03_set_demo.py](code/ch03_set_demo.py)，核心输出：

```text
原始列表: [1, 2, 2, 3, 3, 3]
去重后: {1, 2, 3}
保持顺序去重（另一个列表 [3, 1, 3, 2, 1]）: [3, 1, 2]

a = {1, 2, 3}
b = {3, 4, 5}
并集: {1, 2, 3, 4, 5}
交集: {3}
差集 a - b: {1, 2}
对称差: {1, 2, 4, 5}

共同选课: ['小刚', '小红']
只选 Python: ['小明']
至少选一门: ['小刚', '小明', '小红', '小美']
```

---

## 3.9 五个常见坑

### 坑 1：`{}` 是字典

```python
s = {}
print(type(s))   # <class 'dict'>
```

空集合写 `set()`。

### 坑 2：集合不能下标访问

```python
s = {10, 20, 30}
print(s[0])      # TypeError: 'set' object is not subscriptable
```

需要顺序时，先转成列表并排序：

```python
ordered = sorted(s)
```

### 坑 3：往集合里放列表

```python
s = {[1, 2]}     # TypeError: unhashable type: 'list'
```

改为元组：`{(1, 2)}`。

### 坑 4：依赖集合的输出顺序

```python
print({3, 1, 2})   # 顺序不保证
```

要固定顺序，用 `sorted(set(...))`，或 `dict.fromkeys()` 保持插入顺序。

### 坑 5：一边遍历集合一边增删

```python
s = {1, 2, 3}
for x in s:
    s.add(x + 10)   # RuntimeError: Set changed size during iteration
```

先构造新集合，或遍历 `list(s)` 的副本。

---

## 3.10 随堂练习

打开 [exercises/ch03_set_exercises.py](exercises/ch03_set_exercises.py)，完成 6 个函数。答案在 [exercises/solutions/ch03_set_solutions.py](exercises/solutions/ch03_set_solutions.py)。

| 题号 | 任务 | 练什么 |
|---|---|---|
| 1 | `unique_in_order(items)` 去重并保持第一次出现的顺序 | 集合 + 列表 |
| 2 | `common(a, b)` 返回交集 | `&` |
| 3 | `only_in_first(a, b)` 返回差集 `a - b` | 差集方向 |
| 4 | `symmetric(a, b)` 返回对称差 | `^` |
| 5 | `is_subset(a, b)` 判断 a 是否为 b 的子集 | `<=` |
| 6 | `count_unique_words(text)` 统计不重复单词数（忽略大小写） | 字符串 + 集合 |

示例：

```python
print(unique_in_order([3, 1, 3, 2]))   # [3, 1, 2]
print(common({1, 2, 3}, {3, 4}))       # {3}
print(only_in_first({1, 2, 3}, {3, 4}))# {1, 2}
print(symmetric({1, 2}, {2, 3}))       # {1, 3}
print(count_unique_words("a A b c"))   # 3
```

---

## 3.11 本章自测

- [ ] 空集合怎么创建？为什么不能用 `{}`？
- [ ] `a - b` 和 `b - a` 有什么区别？
- [ ] 集合为什么不能下标访问？
- [ ] 去重且保持顺序，有哪两种写法？
- [ ] 什么情况下集合会报 `unhashable type`？

> 下一章：[第 4 章 字典](chapter04_字典.md)
