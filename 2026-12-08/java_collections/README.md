# Java 集合一日课：从 ArrayList 到学生管理系统

> 日期：2026-12-08　｜　时间：19:00–22:40　｜　环境：JDK 21　｜　主题：List、Set、Map 与 CRUD 实战

这是今天 Python 基础课之后的 **Java 加餐**，放在 `2026-12-08/java_collections/` 下，不影响原来的 Python 讲义。

今天的目标不是背 API，而是三件事：

1. 看到一组数据，能判断该用 `List`、`Set` 还是 `Map`。
2. 能说清楚 `ArrayList` 和 `LinkedList` 的取舍，不背“链表增删一定快”。
3. 能用 `ArrayList` 独立完成一个带校验的控制台 CRUD 项目。

---

## 1. 时间安排

| 时间 | 内容 | 产出 |
|---|---|---|
| 19:00–19:15 | [第 1 章 集合框架总览](chapter01_集合框架总览.md) | 画出 Collection / Map 结构，能区分三者 |
| 19:15–19:28 | [第 2 章 ArrayList](chapter02_ArrayList.md) | 跑通 8 个常用操作 |
| 19:28–19:40 | [第 3 章 LinkedList](chapter03_LinkedList.md) | 理解双向链表与 Deque |
| 19:40–19:50 | [第 4 章 HashSet](chapter04_HashSet.md) | 解释“加三次只剩两个” |
| 19:50–20:00 | [第 5 章 HashMap](chapter05_HashMap.md) | 解释 key 覆盖与快速查找 |
| 20:00–21:00 | [四个编码练习](exercises/练习题.md) | 独立写完 Ex1–Ex4 |
| 21:10–22:10 | [学生管理系统](final_project/任务说明.md) | 完成五项功能 + 三个校验 |
| 22:10–22:40 | [第 6 章 Java / Python 对照](chapter06_综合实战与Python对照.md) | 写一个 Python 词频统计并对照 |

> 时间不够时，优先保证 **练习 1–4** 和 **学生管理系统**；讲义可以课后补读。

---

## 2. 目录说明

```text
java_collections/
├─ README.md                              ← 你正在读的总说明
├─ chapter01_集合框架总览.md
├─ chapter02_ArrayList.md
├─ chapter03_LinkedList.md
├─ chapter04_HashSet.md
├─ chapter05_HashMap.md
├─ chapter06_综合实战与Python对照.md
├─ code/                                  ← 每章可运行示例
│  ├─ Ch01FrameworkDemo.java
│  ├─ Ch02ArrayListDemo.java
│  ├─ Ch03LinkedListDemo.java
│  ├─ Ch04HashSetDemo.java
│  ├─ Ch05HashMapDemo.java
│  └─ Ch06WordFrequency.java
├─ exercises/                             ← 先自己做，再看 solutions
│  ├─ 练习题.md
│  ├─ 阶段测验.md
│  ├─ 阶段测验_答案.md
│  ├─ Ex1ArrayList.java
│  ├─ Ex2LinkedList.java
│  ├─ Ex3HashSet.java
│  ├─ Ex4HashMap.java
│  └─ solutions/
│     ├─ Ex1ArrayList.java
│     ├─ Ex2LinkedList.java
│     ├─ Ex3HashSet.java
│     └─ Ex4HashMap.java
├─ final_project/                         ← 今日验收
│  ├─ 任务说明.md
│  ├─ Student.java                        ← 已给出的模型类
│  ├─ Main.java                           ← 在这里写 CRUD
│  ├─ StudentManagementTest.java          ← 自动验收
│  └─ solution/
│     ├─ Student.java
│     └─ Main.java
└─ python/                                ← Python 对照
   ├─ word_frequency.py
   └─ collections_compare.py
```

---

## 3. 怎么运行

在本文件夹打开 PowerShell，先确认 JDK 可用：

```powershell
java -version
javac -version
```

如果中文显示乱码，先执行：

```powershell
chcp 65001
```

### 运行某一章示例

```powershell
javac -encoding UTF-8 -d out code\Ch02ArrayListDemo.java
java -cp out Ch02ArrayListDemo
```

一次编译全部示例：

```powershell
javac -encoding UTF-8 -d out (Get-ChildItem code\*.java).FullName
java -cp out Ch01FrameworkDemo
```

### 做练习

以练习 1 为例：

```powershell
javac -encoding UTF-8 -d out exercises\Ex1ArrayList.java
java -cp out Ex1ArrayList
```

练习文件末尾有自检，未完成时会抛出 `AssertionError` 并提示哪一项不对。

### 运行学生管理系统

```powershell
cd final_project
javac -encoding UTF-8 Student.java Main.java StudentManagementTest.java
java StudentManagementTest
java Main
```

不想手动输入时，可以运行演示模式：

```powershell
java Main --demo
```

### 运行 Python 对照

```powershell
python python\word_frequency.py
python python\collections_compare.py
```

---

## 4. 先建立一张选择表

| 需求 | 首选 | 原因 |
|---|---|---|
| 按位置保存一串数据，允许重复 | `ArrayList` | 动态数组，按下标访问快 |
| 频繁在头部/尾部插入删除，或当队列用 | `LinkedList` / `ArrayDeque` | 两端操作方便；`LinkedList` 实现了 `Deque` |
| 去重、判断“有没有” | `HashSet` | 元素唯一，`contains` 平均很快 |
| 按 key 查 value | `HashMap` | key 唯一，平均 O(1) 查找 |
| 需要保留插入顺序的 Set | `LinkedHashSet` | 去重且按插入顺序遍历 |
| 需要按 key 排序的 Map | `TreeMap` | 按 key 有序 |

一句话记忆：

- **List = 有顺序、可重复**
- **Set = 不重复、通常无序**
- **Map = 键值对、key 不重复**

---

## 5. 今日验收标准

全部做到才算完成：

- [ ] 能说出数组的 2 个局限，以及集合框架为什么需要 `Collection` 和 `Map` 两条分支。
- [ ] 能独立写出 `ArrayList` 的增删改查、遍历，并解释 `remove(1)` 和 `remove(Integer.valueOf(1))` 的区别。
- [ ] 能说出 `LinkedList` 按索引访问慢的原因，以及它作为 `Deque` 的用法。
- [ ] 能解释 `HashSet` 为什么能去重，`add` 返回 `false` 代表什么。
- [ ] 能解释 `HashMap` 的 key 唯一、`put` 覆盖、`get` 缺失返回 `null`。
- [ ] 四个编码练习全部通过自检。
- [ ] `StudentManagementTest` 输出“全部验收通过”。
- [ ] 能写出 Python 版词频统计，并说出 `list` / `set` / `dict` 与 Java 的对应关系。

---

## 6. 学习建议

- **先预测输出，再运行。** 尤其是 `remove` 的重载和 `HashMap` 的覆盖行为。
- **不要复制整段答案。** 练习至少自己敲一遍；卡住 10 分钟再看提示。
- **每章结束写三句话：** 我学会了什么、我踩了什么坑、什么时候会用它。
- **把编译错误当成信息。** 看不懂时先读第一行错误和行号，不要从头到尾扫。
- **不要提前看 `solutions/`。** 先让自检报错，再对照答案。

从 [第 1 章 集合框架总览](chapter01_集合框架总览.md) 开始。
