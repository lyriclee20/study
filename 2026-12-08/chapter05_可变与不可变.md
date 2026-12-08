# 第 5 章　可变对象与不可变对象

> 本章目标：看懂“变量、对象、引用”的关系，解释 `b = a` 后为什么改一个另一个也变，避开函数参数和默认参数的坑。
>
> 配套代码：[code/ch05_mutability_demo.py](code/ch05_mutability_demo.py)　练习：[exercises/ch05_mutability_exercises.py](exercises/ch05_mutability_exercises.py)

---

## 5.1 最重要的一句话：变量是标签，不是盒子

很多初学者把变量想成一个盒子，赋值就是把东西复制进盒子。Python 不是这样。

```python
a = [1, 2]
b = a
```

更准确的画面是：

```text
a ─┐
   ├──→ [1, 2]   （同一个列表对象）
b ─┘
```

`b = a` 没有复制列表，只是给同一个对象又贴了一个标签。所以：

```python
b.append(3)
print(a)   # [1, 2, 3]
```

想让 `b` 拥有独立的一份，必须**显式复制**：

```python
b = a.copy()
```

---

## 5.2 用 `id`、`type`、`==`、`is` 观察对象

### `id()`：对象的身份

```python
a = [1, 2]
b = a
c = a.copy()

print(id(a))          # 三个数字
print(id(b))          # 和 a 相同
print(id(c))          # 和 a 不同

print(a is b)         # True，同一个对象
print(a is c)         # False，不同对象
print(a == c)         # True，值相等
```

### `==` 与 `is` 的分工

| 运算符 | 比较什么 | 什么时候用 |
|---|---|---|
| `==` | 值是否相等 | 绝大多数业务判断 |
| `is` | 是否是同一个对象 | 判断 `None`、`True`、`False` |

```python
a = [1, 2]
b = [1, 2]

print(a == b)   # True
print(a is b)   # False
```

### 不要用 `is` 比较数字和字符串

```python
a = 257
b = 257
print(a == b)   # True
print(a is b)   # 可能是 False，不要依赖
```

Python 会缓存一些小整数和字符串，`is` 的结果取决于实现细节，不是语言保证。**值比较一律用 `==`。**

判断空值用：

```python
x = None
if x is None:
    print("没有值")
```

---

## 5.3 哪些对象可变，哪些不可变

| 不可变（immutable） | 可变（mutable） |
|---|---|
| `int`、`float`、`bool` | `list` |
| `str` | `dict` |
| `tuple` | `set` |
| `frozenset` | `bytearray` |
| `None`、`bytes` | 大多数自定义对象 |

“不可变”不等于“变量不能重新赋值”。它指的是：**对象本身创建后，内部的值不能改**。

```python
x = 10
x = 20          # 合法：x 指向了一个新的整数对象

s = "hello"
s = "world"     # 合法：s 指向了一个新字符串

t = (1, 2)
t = (3, 4)      # 合法：t 指向了一个新元组
```

但不能改对象内部：

```python
s = "hello"
s[0] = "H"      # TypeError: 'str' object does not support item assignment

t = (1, 2)
t[0] = 9        # TypeError

lst = [1, 2]
lst[0] = 9      # 合法，列表可变
```

---

## 5.4 重新绑定 vs 原地修改

这是本章的核心区分。

### 整数：`+=` 产生新对象

```python
x = 10
print(id(x))

x += 1
print(x)        # 11
print(id(x))    # id 变了
```

整数不可变，`x += 1` 相当于 `x = x + 1`，创建了新整数。

### 列表：`+=` 原地修改

```python
a = [1, 2]
b = a
print(id(a))

a += [3]
print(a)        # [1, 2, 3]
print(b)        # [1, 2, 3]
print(id(a))    # id 没变
```

列表的 `+=` 调用 `__iadd__`，直接在原列表上扩展。因为 `b` 和 `a` 指向同一个对象，所以 `b` 也“变了”。

### 列表：`a = a + [...]` 产生新对象

```python
a = [1, 2]
b = a

a = a + [3]
print(a)        # [1, 2, 3]
print(b)        # [1, 2]
print(a is b)   # False
```

对比记忆：

| 写法 | 对列表的效果 | 其他变量看到变化吗 |
|---|---|---|
| `a.append(3)` | 原地修改 | 会 |
| `a += [3]` | 原地修改 | 会 |
| `a = a + [3]` | 创建新列表 | 不会 |
| `a = a.copy()` 后再改 | 独立副本 | 不会 |

### 元组：`+=` 也是创建新对象

```python
a = (1, 2)
b = a

a += (3,)
print(a)   # (1, 2, 3)
print(b)   # (1, 2)
```

因为元组不可变，`+=` 只能创建新元组再让 `a` 指向它。

### 字符串：所有“修改”都是新建

```python
s = "hello"
t = s

s += " world"
print(s)   # hello world
print(t)   # hello
```

字符串方法如 `upper()`、`replace()` 都返回新字符串，不改变原字符串。

---

## 5.5 函数参数：传的是对象引用

把列表传给函数，函数里修改列表，调用者能看到：

```python
def add_item(lst):
    lst.append(4)

nums = [1, 2, 3]
add_item(nums)
print(nums)   # [1, 2, 3, 4]
```

但如果函数里让参数**重新指向新对象**，调用者的变量不受影响：

```python
def replace(lst):
    lst = [9, 9]
    lst.append(10)
    print("函数内:", lst)

nums = [1, 2, 3]
replace(nums)
print("函数外:", nums)   # [1, 2, 3]
```

原因：`lst = [9, 9]` 只是把函数内的局部标签 `lst` 改指向新列表，`nums` 还指向原列表。

### 想修改调用者的列表，怎么办？

原地改：

```python
def add_item(lst):
    lst.append(4)
```

或者把新列表返回，让调用者接收：

```python
def add_item(lst):
    return lst + [4]

nums = [1, 2, 3]
nums = add_item(nums)
```

> 写函数时要明确：我是“原地修改传入对象”，还是“返回一个新对象”？最好在函数文档里写清楚。

---

## 5.6 可变默认参数：最经典的坑

```python
def add_bad(x, acc=[]):
    acc.append(x)
    return acc

print(add_bad(1))   # [1]
print(add_bad(2))   # [1, 2]  ← 不是 [2]！
```

原因：默认参数只在**函数定义时**求值一次。`acc=[]` 创建的那个列表被所有调用共享。

正确写法：

```python
def add_good(x, acc=None):
    if acc is None:
        acc = []
    acc.append(x)
    return acc

print(add_good(1))   # [1]
print(add_good(2))   # [2]
```

同样的坑也出现在：

```python
def add_student(name, students=[]):
    students.append(name)
    return students
```

规则：**默认参数不要用列表、字典、集合；用 `None` 作为占位，再在函数内创建。**

---

## 5.7 浅拷贝 vs 深拷贝

### 赋值不是拷贝

```python
a = [1, 2]
b = a          # 同一个对象
```

### 浅拷贝：只复制外层

```python
a = [1, 2]
b = a.copy()   # 或 a[:]、list(a)

b.append(3)
print(a)       # [1, 2]
print(b)       # [1, 2, 3]
```

外层独立了。但如果元素本身是可变对象，内层仍然共享：

```python
a = [[1, 2], [3, 4]]
b = a.copy()

b[0].append(99)
print(a)   # [[1, 2, 99], [3, 4]]
print(b)   # [[1, 2, 99], [3, 4]]
```

图示：

```text
a ──→ [ 外层列表 ]
         │
         ├──→ [1, 2, 99]  ← b[0] 和 a[0] 是同一个内层列表
         └──→ [3, 4]

b ──→ [ 新的外层列表 ]
         │
         ├──→ 同一个 [1, 2, 99]
         └──→ 同一个 [3, 4]
```

### 深拷贝：递归复制所有层

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

b[0].append(99)
print(a)   # [[1, 2], [3, 4]]
print(b)   # [[1, 2, 99], [3, 4]]
```

| 方式 | 外层 | 内层可变对象 | 适用 |
|---|---|---|---|
| `b = a` | 共享 | 共享 | 只是想换个名字 |
| `a.copy()` / `a[:]` / `list(a)` | 独立 | 共享 | 一维列表 |
| `copy.deepcopy(a)` | 独立 | 独立 | 嵌套列表/字典 |

### 嵌套列表的创建坑

```python
matrix = [[0] * 3] * 3
matrix[0][0] = 1
print(matrix)
# [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

因为 `* 3` 复制的是**同一个内层列表的引用**。正确写法：

```python
matrix = [[0] * 3 for _ in range(3)]
matrix[0][0] = 1
print(matrix)
# [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

### 字典的浅拷贝

```python
a = {"scores": [90, 85]}
b = a.copy()

b["scores"].append(100)
print(a)   # {'scores': [90, 85, 100]}
```

要完全独立，用 `copy.deepcopy(a)`。

---

## 5.8 为什么字典的键必须不可变

字典靠哈希值快速定位键。如果键对象的内容能变，哈希值就可能变，字典就找不到它了。

```python
d = {"a": 1}       # 字符串不可变，可以
d[(1, 2)] = "A"    # 元组元素都不可变，可以
d[[1, 2]] = "B"    # TypeError: unhashable type: 'list'
```

元组也不是永远能当键：

```python
d = {(1, [2, 3]): "x"}   # TypeError，因为里面有列表
```

判断标准：**这个对象（包括内部所有元素）是否可哈希且不会变。**

集合的元素同理：

```python
s = {(1, 2), (3, 4)}   # 可以
s = {[1, 2]}           # TypeError
```

---

## 5.9 完整示例

运行 [code/ch05_mutability_demo.py](code/ch05_mutability_demo.py)，重点观察 `id` 和列表内容的变化。核心输出：

```text
a 和 b 是同一对象: True
b.append 后 a: [1, 2, 3]

x: 11
x += 1 后 id 变了: True

a += [3] 后 a: [1, 2, 3] b: [1, 2, 3]
a = a + [3] 后 a: [1, 2, 3] b: [1, 2]

t1: (1, 2, 3) t2: (1, 2)
s1: hello world s2: hello

函数内修改后 nums: [1, 2, 3, 4]
函数内重新赋值后 nums: [1, 2, 3]

add_bad 两次调用: [1] [1, 2]
add_good 两次调用: [1] [2]

浅拷贝后 a: [[1, 2, 99], [3, 4]]
深拷贝后 a: [[1, 2], [3, 4]]

共享行的矩阵: [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
独立行的矩阵: [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

---

## 5.10 五个常见坑

### 坑 1：把赋值当复制

```python
a = [1, 2]
b = a
b.append(3)
print(a)   # [1, 2, 3]
```

### 坑 2：以为 `copy()` 能复制所有层

```python
a = [[1], [2]]
b = a.copy()
b[0].append(9)
print(a)   # [[1, 9], [2]]
```

嵌套结构用 `copy.deepcopy()`。

### 坑 3：可变默认参数

```python
def f(x, acc=[]):
    acc.append(x)
    return acc
```

用 `acc=None`。

### 坑 4：用 `is` 比较值

```python
a = 1000
b = 1000
print(a is b)   # 可能是 False
print(a == b)   # True
```

### 坑 5：用 `*` 创建嵌套列表

```python
matrix = [[0] * 3] * 3   # 三行是同一个列表
```

用列表推导式。

---

## 5.11 先预测，再运行

不要运行，先写下输出，再对照 [exercises/solutions/ch05_mutability_solutions.py](exercises/solutions/ch05_mutability_solutions.py) 顶部的答案。

```python
# 题 1
a = [1, 2]
b = a
b += [3]
print(a)

# 题 2
a = (1, 2)
b = a
b += (3,)
print(a)

# 题 3
x = 10
y = x
y += 1
print(x)

# 题 4
def f(lst):
    lst.append(4)

nums = [1]
f(nums)
print(nums)

# 题 5
def f(lst):
    lst = [9]

nums = [1]
f(nums)
print(nums)

# 题 6
matrix = [[0] * 2] * 2
matrix[0][0] = 1
print(matrix)

# 题 7
d = {}
d[(1, 2)] = "A"
print(d)
```

---

## 5.12 随堂练习

打开 [exercises/ch05_mutability_exercises.py](exercises/ch05_mutability_exercises.py)，完成 7 个函数。答案在 [exercises/solutions/ch05_mutability_solutions.py](exercises/solutions/ch05_mutability_solutions.py)。

| 题号 | 任务 | 练什么 |
|---|---|---|
| 1 | `alias_demo()` 让 a、b 指向同一列表，b 追加 3，返回 a | 别名 |
| 2 | `copy_demo()` 复制列表后追加，返回 `(a, b)` | 浅拷贝 |
| 3 | `mutate_list(lst)` 原地追加 99 并返回 | 原地修改 |
| 4 | `rebind_list(lst)` 让参数指向新列表并返回 | 重新绑定 |
| 5 | `make_matrix(rows, cols)` 生成各行独立的零矩阵 | 嵌套列表 |
| 6 | `safe_append(value, acc=None)` 避免共享默认列表 | 默认参数 |
| 7 | `deep_copy_nested(data)` 返回完全独立的深拷贝 | deepcopy |

示例：

```python
print(alias_demo())          # [1, 2, 3]
print(copy_demo())           # ([1, 2], [1, 2, 3])
print(make_matrix(2, 2))     # [[0, 0], [0, 0]]
print(safe_append(1))        # [1]
print(safe_append(2))        # [2]
```

---

## 5.13 一页总结

| 概念 | 关键点 |
|---|---|
| 变量 | 标签/引用，不是装值的盒子 |
| 赋值 | `b = a` 不复制，只增加一个引用 |
| `==` / `is` | 值相等 / 对象相同；`None` 用 `is` |
| 不可变 | `int`、`str`、`tuple`；内部不能改，重新赋值是换对象 |
| 可变 | `list`、`dict`、`set`；原地修改会影响所有引用 |
| 函数参数 | 传对象引用；原地改可见，重新绑定不可见 |
| 默认参数 | 不要用 `[]`、`{}`、`set()`；用 `None` |
| 拷贝 | 浅拷贝只复制外层；嵌套用 `deepcopy` |
| 字典键 | 必须可哈希；列表不行，纯不可变元组可以 |

自测：

- [ ] `a = [1]; b = a; b += [2]` 后 `a` 是什么？
- [ ] `a = (1,); b = a; b += (2,)` 后 `a` 是什么？
- [ ] 为什么 `def f(x, acc=[]): ...` 会跨调用累积？
- [ ] 浅拷贝和深拷贝的区别是什么？
- [ ] 为什么列表不能做字典键？

> 学完这一章，进入 [期末项目](final_project/任务说明.md)，把五章合起来用。
