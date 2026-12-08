# 第 2 章　元组：一旦确定，就不再改

> 本章目标：理解元组的“不可变”，掌握解包，并能在正确场景选择元组而不是列表。
>
> 配套代码：[code/ch02_tuple_demo.py](code/ch02_tuple_demo.py)　练习：[exercises/ch02_tuple_exercises.py](exercises/ch02_tuple_exercises.py)

---

## 2.1 先看一个真实需求

一条学生记录包含姓名、年龄、成绩：

```python
student = ("小明", 18, 92)
```

这三个值有固定的含义和顺序，通常不需要把“小明”改成“小红”，也不应该在中间插入第四个字段。这种**结构固定、只读**的数据，就适合用元组。

一句话对比：

- 列表是“一排可以增删改的格子”。
- 元组是“一张写好就不擦改的卡片”。

---

## 2.2 创建元组

### 圆括号 + 逗号

```python
point = (3, 5)
student = ("小明", 18, 92)
empty = ()
```

### 单元素元组必须有逗号

这是最容易错的点：

```python
a = (42)      # 这是整数 42，不是元组
b = (42,)     # 这是只含一个元素的元组
c = 42,       # 也可以，逗号才是关键
```

验证：

```python
print(type((42)))    # <class 'int'>
print(type((42,)))   # <class 'tuple'>
```

### 圆括号有时可以省略

```python
point = 3, 5
print(point)         # (3, 5)
```

但为了可读性，建议多数时候保留圆括号。

### 用 `tuple()` 转换

```python
print(tuple([1, 2, 3]))     # (1, 2, 3)
print(tuple("abc"))         # ('a', 'b', 'c')
print(tuple(range(3)))      # (0, 1, 2)
```

### 打包（packing）

把多个值用逗号放在一起，会自动打包成元组：

```python
student = "小明", 18, 92
```

---

## 2.3 索引和切片：用法和列表一样

```python
student = ("小明", 18, 92)

print(student[0])      # 小明
print(student[-1])     # 92
print(student[1:])     # (18, 92)
print(student[::-1])   # (92, 18, '小明')
print(len(student))    # 3
print(18 in student)   # True
```

注意：**切片返回的仍是元组**，不是列表。

```python
print(type(student[1:]))   # <class 'tuple'>
```

---

## 2.4 “不可变”到底是什么意思

### 不能按下标修改

```python
student = ("小明", 18, 92)
student[1] = 19
# TypeError: 'tuple' object does not support item assignment
```

也不能 `append`、`remove`、`sort`：

```python
student.append("新同学")   # AttributeError
```

### 但“变量重新赋值”不是修改元组

```python
student = ("小明", 18)
student = ("小红", 19)
```

这不是把原来的元组改了，而是让 `student` 这个名字**指向了一个新元组**。原来的元组如果没有别的名字引用，就会被回收。

```python
a = (1, 2)
print(id(a))

a = a + (3,)       # 拼接产生新元组
print(a)           # (1, 2, 3)
print(id(a))       # id 变了
```

### `+=` 对元组也是“换一个新对象”

```python
a = (1, 2)
b = a

a += (3,)
print(a)   # (1, 2, 3)
print(b)   # (1, 2)，b 仍指向旧元组
```

这一点和列表不同，第 5 章会并排对比。

### 元组里可以放可变对象

“元组不可变”指的是：**元组中每个位置指向的对象不能换**。如果那个对象本身可变，它内部仍能改。

```python
t = (1, [2, 3])
t[1].append(4)
print(t)          # (1, [2, 3, 4])

t[1] = [9]        # TypeError：不能换掉这个位置
```

所以“元组一定可以当字典键”也不严谨：如果里面装了列表，它仍然不可哈希。

```python
hash((1, 2))          # 可以
hash((1, [2, 3]))     # TypeError: unhashable type: 'list'
```

---

## 2.5 解包：元组最常用的技能

### 一一对应地拆开

```python
student = ("小明", 18, 92)
name, age, score = student

print(name)    # 小明
print(age)     # 18
print(score)   # 92
```

变量个数必须和元素个数一致，否则报 `ValueError`。

### 用 `*` 收集剩余部分

```python
first, *middle, last = (1, 2, 3, 4, 5)
print(first)    # 1
print(middle)   # [2, 3, 4]（注意是列表）
print(last)     # 5
```

### 交换两个变量

```python
a, b = 1, 2
a, b = b, a
print(a, b)     # 2 1
```

右边先组成元组 `(2, 1)`，再解包给左边。

### 函数返回多个值

```python
def min_max(numbers):
    return min(numbers), max(numbers)
```

调用：

```python
low, high = min_max([7, 2, 9, 4])
print(low, high)    # 2 9
```

本质上函数返回的是一个元组。

---

### 去掉首尾空格
```python
full_name = "  Ada Lovelace  "
full_name.strip()
# 'Ada Lovelace' 
```

### 用间隔符分开(以空格为例)
```python
full_name = "  Ada Lovelace  "

full_name.strip()
# 'Ada Lovelace'        去掉首尾空格

full_name.strip().split(" ", 1)
# ['Ada', 'Lovelace']   按空格切一刀，得到列表,1表示最多切一次

```

## 2.6 常用操作

```python
t = (10, 20, 20, 30)

print(t.count(20))    # 2
print(t.index(20))    # 1，第一次出现的位置
print(t + (40,))      # (10, 20, 20, 30, 40)，新元组
print(t * 2)          # 重复两次，新元组
print(sorted(t))      # [10, 20, 20, 30]，注意返回列表
print(max(t), min(t), sum(t))  # 30 10 80
```

> `sorted()` 对任何可迭代对象都返回**列表**；元组没有 `sort()` 方法。

---

## 2.7 元组适合什么场景

### 1. 固定字段的记录

```python
student = ("小明", 18, 92)
color = (255, 128, 0)
date = (2026, 12, 8)
```

字段含义由位置约定，数据量小，不需要可变。

### 2. 坐标、区间、尺寸

```python
point = (3.5, 4.2)
rectangle = (0, 0, 100, 50)    # x, y, width, height
```

### 3. 字典的键 / 集合的元素

元组可哈希（元素都可哈希时），所以可以：

```python
distance = {
    (0, 0): 0,
    (3, 4): 5,
}
```

列表不能做字典键：

```python
d = {[1, 2]: "x"}   # TypeError: unhashable type: 'list'
```

### 4. 函数返回多个值

```python
def analyze(scores):
    return len(scores), sum(scores) / len(scores), max(scores)

count, avg, top = analyze([80, 90, 100])
```

### 5. 遍历字典时拿到 `(key, value)`

```python
for key, value in {"a": 1, "b": 2}.items():
    print(key, value)
```

`items()` 每次产出的就是一个二元组。

### 6. 固定配置、常量

```python
DB_CONFIG = ("localhost", 3306, "school")
```

如果你希望别人“不要改这项配置”，元组本身就是一种约束。

---

## 2.8 列表 vs 元组

| 对比点 | 列表 `list` | 元组 `tuple` |
|---|---|---|
| 写法 | `[1, 2, 3]` | `(1, 2, 3)` |
| 可变性 | 可增删改 | 不可增删改 |
| 方法 | 很多（append/remove/sort…） | 少（count/index） |
| 能否作字典键 | 不能 | 元素都可哈希时可以 |
| 语义 | 一组同类数据，数量可能变化 | 一条固定记录，结构稳定 |
| 典型场景 | 成绩列表、待办事项 | 坐标、记录、多返回值 |

选择建议：

- 数据会变、数量会变 → 列表。
- 数据是“一条记录”、字段固定、希望防止误改 → 元组。
- 不确定时，先用列表；等发现“它其实不该被改”，再换成元组。

---

## 2.9 完整示例

运行 [code/ch02_tuple_demo.py](code/ch02_tuple_demo.py)，核心输出：

```text
student: ('小明', 18, 92)
姓名: 小明, 年龄: 18, 成绩: 92
切片 student[1:]: (18, 92)
最低分: 2, 最高分: 9
交换后: a=2, b=1
修改内部列表后: (1, [2, 3, 4])
```

关键代码：

```python
student = ("小明", 18, 92)
name, age, score = student

def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([7, 2, 9, 4])

a, b = 1, 2
a, b = b, a

t = (1, [2, 3])
t[1].append(4)
```

---

## 2.10 四个常见坑

### 坑 1：单元素没写逗号

```python
t = (5)
print(type(t))   # <class 'int'>
```

### 坑 2：以为元组里的列表也不能改

```python
t = (1, [2, 3])
t[1].append(4)   # 可以
print(t)         # (1, [2, 3, 4])
```

### 坑 3：对元组调用列表方法

```python
t = (3, 1, 2)
t.sort()         # AttributeError
```

正确写法：

```python
t = tuple(sorted(t))
```

### 坑 4：解包数量不匹配

```python
a, b = (1, 2, 3)
# ValueError: too many values to unpack
```

用 `*rest` 收集多余项，或检查数据长度。

---

## 2.11 随堂练习

打开 [exercises/ch02_tuple_exercises.py](exercises/ch02_tuple_exercises.py)，完成 6 个函数。答案在 [exercises/solutions/ch02_tuple_solutions.py](exercises/solutions/ch02_tuple_solutions.py)。

| 题号 | 任务 | 练什么 |
|---|---|---|
| 1 | `min_max(nums)` 返回 `(最小值, 最大值)`；空列表返回 `(None, None)` | 返回元组、边界 |
| 2 | `distance(p1, p2)` 返回两点欧氏距离 | 解包、数学运算 |
| 3 | `split_name(full_name)` 把 `"Ada Lovelace"` 拆成 `("Ada", "Lovelace")` | `split`、`tuple()` |
| 4 | `swap(a, b)` 返回交换后的 `(b, a)` | 打包/解包 |
| 5 | `append_to_inner(t, value)` 向元组内的列表追加元素，并返回该元组 | 不可变的边界 |
| 6 | `safe_get(t, index)` 返回元素；越界返回 `None` | 索引、边界判断 |

示例：

```python
print(min_max([7, 2, 9, 4]))          # (2, 9)
print(distance((0, 0), (3, 4)))       # 5.0
print(split_name("Ada Lovelace"))     # ('Ada', 'Lovelace')
print(swap(1, 2))                     # (2, 1)
```

---

## 2.12 本章自测

- [ ] `(5)` 和 `(5,)` 有什么区别？
- [ ] 元组不可变，为什么 `t = (1, [2])` 里的列表还能 `append`？
- [ ] 元组什么时候不能做字典键？
- [ ] 函数 `return a, b` 返回的到底是什么类型？
- [ ] 说出三个适合用元组的场景。

> 下一章：[第 3 章 集合](chapter03_集合.md)
