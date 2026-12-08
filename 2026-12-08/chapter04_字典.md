# 第 4 章　字典：用“名字”查数据

> 本章目标：用字典保存一条结构化记录，熟练完成按键取值、增改、删除、遍历，并能处理“列表套字典”。
>
> 配套代码：[code/ch04_dict_demo.py](code/ch04_dict_demo.py)　练习：[exercises/ch04_dict_exercises.py](exercises/ch04_dict_exercises.py)

---

## 4.1 从“查字典”理解键值对

列表靠位置找数据：`scores[0]`。
字典靠**键（key）**找数据：`student["name"]`。

```python
student = {
    "name": "小明",
    "age": 18,
    "score": 92,
}
```

- `"name"`、`"age"`、`"score"` 是键（key）。
- `"小明"`、`18`、`92` 是对应的值（value）。
- 一个键只能对应一个值；键不能重复。
- 值可以是任意类型：数字、字符串、列表、另一个字典……

字典表达的是“**一条有字段的记录**”，这正是学生信息、商品、用户资料的自然结构。

---

## 4.2 创建字典

### 字面量

```python
student = {"name": "小明", "age": 18, "score": 92}
empty = {}
```

### `dict()` 构造

```python
student = dict(name="小明", age=18, score=92)
pairs = dict([("name", "小红"), ("age", 19)])
```

### 键值对列表转字典

```python
pairs = [("a", 1), ("b", 2)]
print(dict(pairs))    # {'a': 1, 'b': 2}
```

### `fromkeys()` 批量建键

```python
keys = ["name", "age", "score"]
print(dict.fromkeys(keys, 0))
# {'name': 0, 'age': 0, 'score': 0}
```

### 字典推导式

```python
squares = {x: x * x for x in range(1, 5)}
print(squares)   # {1: 1, 2: 4, 3: 9, 4: 16}
```

### 键的规则

- 键必须**可哈希**：字符串、数字、元组（元素都可哈希）可以；列表、字典、集合不行。
- 键唯一：重复赋值会覆盖旧值。
- Python 3.7+ 保留**插入顺序**：先放的键先出现，但这不是按 key 排序。

```python
d = {"b": 2, "a": 1}
print(d)          # {'b': 2, 'a': 1}，保持插入顺序
print(sorted(d))  # ['a', 'b']，排序要自己做
```

---

## 4.3 取值：`[]` 与 `get()`

### 用 `[]` 取值

```python
student = {"name": "小明", "age": 18, "score": 92}

print(student["name"])    # 小明
print(student["score"])   # 92
```

键不存在会报 `KeyError`：

```python
print(student["phone"])   # KeyError: 'phone'
```

### 用 `get()` 安全取值

```python
print(student.get("phone"))          # None
print(student.get("phone", "未填写")) # 未填写
print(student.get("score", 0))       # 92
```

`get()` 只读取，**不会把键写进字典**：

```python
student.get("city", "北京")
print("city" in student)   # False
```

### 判断键是否存在

```python
print("name" in student)   # True
print("phone" in student)  # False
```

> `in` 对字典默认判断的是**键**，不是值。

---

## 4.4 新增和修改

### 直接赋值

```python
student = {"name": "小明", "age": 18}

student["score"] = 92      # 键不存在：新增
student["age"] = 19        # 键存在：修改
print(student)             # {'name': '小明', 'age': 19, 'score': 92}
```

### `update()` 批量更新

```python
student.update({"score": 95, "city": "北京"})
print(student)
# {'name': '小明', 'age': 19, 'score': 95, 'city': '北京'}
```

已存在的键被覆盖，不存在的键被加入。

### `setdefault()`：有就取，没有就设

```python
student = {"name": "小明"}

city = student.setdefault("city", "北京")
print(city)              # 北京
print(student)           # {'name': '小明', 'city': '北京'}

name = student.setdefault("name", "无名")
print(name)              # 小明，已存在，不覆盖
```

和 `get()` 的区别：

| 方法 | 键不存在时 | 会修改字典吗 |
|---|---|---|
| `get(k, default)` | 返回 default | 不会 |
| `setdefault(k, default)` | 插入 `k: default` 并返回 | 会 |

### 合并字典

```python
a = {"x": 1}
b = {"y": 2, "x": 9}

print({**a, **b})   # {'x': 9, 'y': 2}，后者覆盖前者
print(a | b)        # Python 3.9+ 也可以
```

---

## 4.5 删除

```python
student = {"name": "小明", "age": 18, "score": 92}

del student["age"]          # 按键删除
score = student.pop("score")  # 删除并返回值
print(score)                # 92

item = student.popitem()    # 删除并返回最后插入的键值对
print(item)                 # ('name', '小明')

student.clear()             # 清空
```

带默认值的 `pop()` 可以避免 `KeyError`：

```python
d = {"a": 1}
print(d.pop("b", 0))   # 0
```

| 操作 | 作用 | 键不存在时 |
|---|---|---|
| `del d[k]` | 删除 | `KeyError` |
| `d.pop(k)` | 删除并返回值 | `KeyError` |
| `d.pop(k, default)` | 删除并返回值 | 返回 default |
| `d.popitem()` | 删除最后一项 | 空字典时 `KeyError` |
| `d.clear()` | 清空 | — |

---

## 4.6 遍历字典

```python
student = {"name": "小明", "age": 18, "score": 92}

for key in student:              # 默认遍历键
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)
```

`keys()`、`values()`、`items()` 返回的是**视图**，会跟随字典变化：

```python
keys = student.keys()
student["city"] = "北京"
print(list(keys))   # ['name', 'age', 'score', 'city']
```

### 按值排序

```python
scores = {"小明": 92, "小红": 85, "小美": 96}

for name, score in sorted(scores.items(), key=lambda item: item[1], reverse=True):
    print(name, score)
```

输出：

```text
小美 96
小明 92
小红 85
```

`lambda item: item[1]` 是一个临时小函数：传入 `(name, score)`，返回 `score`，告诉 `sorted` 按成绩排。

> 如果只想拿名字列表：`sorted(scores, key=scores.get, reverse=True)` 也可以。

---

## 4.7 嵌套：列表套字典、字典套列表

### 列表套字典（最常用）

```python
students = [
    {"name": "小明", "age": 18, "score": 92},
    {"name": "小红", "age": 19, "score": 85},
    {"name": "小刚", "age": 17, "score": 78},
]

for s in students:
    print(s["name"], s["score"])
```

这就是期末项目的数据结构：**外层列表保存多名学生，内层字典保存一名学生的字段。**

取第二个学生的成绩：

```python
print(students[1]["score"])   # 85
```

### 字典套列表

```python
groups = {
    "优秀": ["小明", "小美"],
    "良好": ["小红"],
}
print(groups["优秀"])   # ['小明', '小美']
```

### 字典套字典

```python
school = {
    "一班": {"teacher": "王老师", "count": 30},
    "二班": {"teacher": "李老师", "count": 28},
}
print(school["一班"]["teacher"])   # 王老师
```

---

## 4.8 两个高频套路

### 套路 1：计数

```python
words = ["apple", "banana", "apple", "orange", "apple"]
counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)   # {'apple': 3, 'banana': 1, 'orange': 1}
```

### 套路 2：分组

```python
students = [
    {"name": "小明", "score": 92},
    {"name": "小红", "score": 85},
    {"name": "小美", "score": 96},
]

groups = {}
for s in students:
    level = "优秀" if s["score"] >= 90 else "良好"
    groups.setdefault(level, []).append(s["name"])

print(groups)
# {'优秀': ['小明', '小美'], '良好': ['小红']}
```

`setdefault(level, [])` 的意思是：这个分组还没有，就先放一个空列表；然后往列表里追加名字。

---

## 4.9 完整示例

运行 [code/ch04_dict_demo.py](code/ch04_dict_demo.py)，核心输出：

```text
student: {'name': '小明', 'age': 18, 'score': 92}
姓名: 小明
不存在的键 get 结果: None
带默认值: 未填写
更新后: {'name': '小明', 'age': 19, 'score': 95, 'city': '北京'}
所有键: ['name', 'age', 'score', 'city']
按成绩排序: [('小美', 96), ('小明', 92), ('小红', 85)]
单词计数: {'apple': 3, 'banana': 1}
分组: {'优秀': ['小明', '小美'], '良好': ['小红']}
```

---

## 4.10 五个常见坑

### 坑 1：用 `[]` 取不存在的键

```python
student = {"name": "小明"}
print(student["phone"])        # KeyError
print(student.get("phone", ""))# 安全
```

### 坑 2：以为 `get()` 会写入默认值

```python
student = {"name": "小明"}
student.get("city", "北京")
print(student)   # {'name': '小明'}，没有 city
```

要写入用 `setdefault()`。

### 坑 3：用列表做键

```python
d = {[1, 2]: "x"}   # TypeError: unhashable type: 'list'
```

改成元组：`{(1, 2): "x"}`。

### 坑 4：遍历字典时增删键

```python
d = {"a": 1, "b": 2}
for k in d:
    if k == "a":
        del d[k]   # RuntimeError: dictionary changed size during iteration
```

先收集要删的键，再统一删除：

```python
for k in list(d):
    if k == "a":
        del d[k]
```

### 坑 5：`d2 = d1` 不是复制

```python
d1 = {"a": 1}
d2 = d1
d2["b"] = 2
print(d1)   # {'a': 1, 'b': 2}
```

浅拷贝用 `d1.copy()` 或 `dict(d1)`。嵌套结构需要 `copy.deepcopy()`，第 5 章会讲。

---

## 4.11 随堂练习

打开 [exercises/ch04_dict_exercises.py](exercises/ch04_dict_exercises.py)，完成 7 个函数。答案在 [exercises/solutions/ch04_dict_solutions.py](exercises/solutions/ch04_dict_solutions.py)。

| 题号 | 任务 | 练什么 |
|---|---|---|
| 1 | `build_student(name, age, score)` 返回含三个键的字典 | 创建 |
| 2 | `get_score(student, default=0)` 安全取成绩 | `get` |
| 3 | `bump_score(student, delta)` 原地加分并返回字典 | 修改 |
| 4 | `count_words(words)` 统计每个单词出现次数 | 计数套路 |
| 5 | `invert(d)` 交换键和值（假设值不重复） | 遍历 items |
| 6 | `students_above(students, threshold=80)` 返回成绩大于阈值的学生姓名列表 | 列表套字典 |
| 7 | `sort_by_score(students)` 返回按成绩降序的新列表，不修改原列表 | sorted、key |

示例：

```python
print(build_student("小明", 18, 92))
# {'name': '小明', 'age': 18, 'score': 92}

print(count_words(["a", "b", "a"]))   # {'a': 2, 'b': 1}
print(invert({"a": 1, "b": 2}))       # {1: 'a', 2: 'b'}
```

---

## 4.12 本章自测

- [ ] `d["missing"]` 和 `d.get("missing")` 有什么区别？
- [ ] `get()` 和 `setdefault()` 最关键的区别是什么？
- [ ] 字典的键有什么限制？为什么列表不能做键？
- [ ] 怎样按值对字典排序？
- [ ] “列表套字典”中，如何取出第二个学生的成绩？

> 下一章：[第 5 章 可变与不可变](chapter05_可变与不可变.md)
