# Python 基础数据结构一日课

> 日期：2026-12-08　｜　环境：Python 3.12　｜　主题：列表、元组、集合、字典、可变与不可变对象

今天不从“背语法”开始，而是围绕一个目标：**能把一组数据存好、查好、算好，并说清楚为什么这样选类型。**

学完后的验收项目是：读取一组学生信息，完成筛选、平均分、最高分和简单统计。

---

## 1. 今天的学习路线

| 顺序 | 章节 | 核心问题 | 建议时间 |
|---|---|---|---|
| 1 | [第 1 章 列表](chapter01_列表.md) | 一排有顺序、可修改的数据怎么用？ | 35 分钟 |
| 2 | [第 2 章 元组](chapter02_元组.md) | 哪些数据一旦确定就不该被修改？ | 25 分钟 |
| 3 | [第 3 章 集合](chapter03_集合.md) | 如何去重、做交并差？ | 30 分钟 |
| 4 | [第 4 章 字典](chapter04_字典.md) | 如何按“名字”快速查数据？ | 40 分钟 |
| 5 | [第 5 章 可变与不可变](chapter05_可变与不可变.md) | 为什么改了一个变量，另一个也变了？ | 30 分钟 |
| 6 | [期末项目：学生成绩分析](final_project/任务说明.md) | 把前五章合起来解决一个真实小任务 | 60–90 分钟 |

> 不要一口气看完。每章按「读知识 → 跑示例 → 做练习 → 对答案 → 写一句总结」完成后再进入下一章。

---

## 2. 目录说明

```text
2026-12-08/
├─ README.md                     ← 你正在读的总说明
├─ chapter01_列表.md
├─ chapter02_元组.md
├─ chapter03_集合.md
├─ chapter04_字典.md
├─ chapter05_可变与不可变.md
├─ code/                         ← 每章配套的可运行示例
│  ├─ ch01_list_demo.py
│  ├─ ch02_tuple_demo.py
│  ├─ ch03_set_demo.py
│  ├─ ch04_dict_demo.py
│  └─ ch05_mutability_demo.py
├─ exercises/                    ← 先自己做，再打开 solutions
│  ├─ ch01_list_exercises.py
│  ├─ ch02_tuple_exercises.py
│  ├─ ch03_set_exercises.py
│  ├─ ch04_dict_exercises.py
│  ├─ ch05_mutability_exercises.py
│  └─ solutions/
│     ├─ ch01_list_solutions.py
│     ├─ ch02_tuple_solutions.py
│     ├─ ch03_set_solutions.py
│     ├─ ch04_dict_solutions.py
│     └─ ch05_mutability_solutions.py
└─ final_project/                ← 今日验收
   ├─ 任务说明.md
   ├─ student_data.py            ← 在这里写你的代码
   ├─ student_data_solution.py   ← 参考实现（做完再看）
   └─ test_student_data.py       ← 自动验收脚本
```

---

## 3. 怎么运行

在本文件夹打开终端（PowerShell），先确认 Python 可用：

```powershell
python --version
```

> 如果终端里的中文显示成乱码，先执行 `chcp 65001` 再运行。本目录的脚本已经把标准输出设置为 UTF-8。

运行某一章的示例：

```powershell
python code/ch01_list_demo.py
python code/ch02_tuple_demo.py
python code/ch03_set_demo.py
python code/ch04_dict_demo.py
python code/ch05_mutability_demo.py
```

做练习（文件里是 TODO，填完后运行；断言失败会指出哪一题不对）：

```powershell
python exercises/ch01_list_exercises.py
```

对答案：

```powershell
python exercises/solutions/ch01_list_solutions.py
```

> 练习文件底部的 `assert` 是“自动判卷”。先自己写，报错时看断言消息，再决定是否看答案。

---

## 4. 一张表先建立直觉

| 类型 | 写法示例 | 有序？ | 可变？ | 能重复？ | 能用下标？ | 典型场景 |
|---|---|---|---|---|---|---|
| `list` | `[1, 2, 3]` | 是 | 是 | 是 | 是 | 一排成绩、待办事项、查询结果 |
| `tuple` | `(1, 2, 3)` | 是 | 否 | 是 | 是 | 坐标、固定记录、函数返回多个值 |
| `set` | `{1, 2, 3}` | 否 | 是 | 否 | 否 | 去重、交并差、成员判断 |
| `dict` | `{"name": "小明"}` | 是（插入顺序） | 是 | 键不能重复 | 用键访问 | 带字段的一条记录、计数、分组 |

三个最容易混的点：

1. `{}` 是空字典，不是空集合；空集合必须写 `set()`。
2. 元组不可变，但如果里面装了列表，列表本身仍可改。
3. 字典的“有序”是指保留插入顺序，不是按 key 自动排序。

---

## 5. 今日验收标准

全部做到，才算完成今天的学习：

- [ ] 能独立写出列表的创建、索引、切片、增删改查。
- [ ] 能说出元组和列表的 3 个区别，并举例说明元组的适用场景。
- [ ] 能用集合完成去重、交集、并集、差集。
- [ ] 能用字典保存一条结构化数据，并安全地取值、更新、遍历。
- [ ] 能解释“变量赋值不是复制”“可变默认参数”这两个坑。
- [ ] `final_project/student_data.py` 写完，且自动验收全部通过。

验收命令：

```powershell
cd final_project
python test_student_data.py
```

看到 `全部验收通过` 即完成。

想对照参考实现：

```powershell
python test_student_data.py solution
```

---

## 6. 学习建议（很重要）

- **先预测，再运行。** 每段示例先在心里算输出，再运行对照；错误预测就是今天的重点。
- **不要复制粘贴。** 练习至少手敲一遍，尤其是切片和字典遍历。
- **用 `print` 和 `id` 观察。** 第 5 章的对象身份问题，靠肉眼看代码很容易误判。
- **每章结束写三句话：** 我学会了什么、我踩了什么坑、我什么时候会用它。
- **卡住超过 10 分钟再看答案。** 看答案后合上，自己重写一遍。

开始吧，从 [第 1 章 列表](chapter01_列表.md) 进入。
