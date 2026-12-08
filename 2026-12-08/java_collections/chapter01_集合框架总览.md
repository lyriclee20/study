# 第 1 章　集合框架总览：为什么需要 List、Set、Map

> 本章目标：理解数组的局限，分清 `Collection` 与 `Map` 两条分支，并能根据需求选择 `List`、`Set`、`Map`。
>
> 配套示例：[code/Ch01FrameworkDemo.java](code/Ch01FrameworkDemo.java)

---

## 1.1 先看数组的四个局限

数组不是没用，而是它适合“长度固定、主要按下标访问”的场景。真正做业务时，很快会遇到下面这些问题。

### 局限 1：长度固定

```java
String[] names = new String[3];
names[0] = "Alice";
names[1] = "Bob";
names[2] = "Carol";

// names[3] = "Tom";   // ArrayIndexOutOfBoundsException
```

数组一旦创建，长度就不能变。想再加一个人，只能新建一个更大的数组，再把旧数据复制过去。

### 局限 2：插入和删除要自己搬数据

在数组中间删除 `Bob`，后面的元素都要往前挪：

```text
删除前： [Alice] [Bob] [Carol] [ _ ]
删除后： [Alice] [Carol] [ _ ] [ _ ]
                 ↑ 后面的元素整体左移
```

数组本身不会帮你做这件事，需要手写循环。

### 局限 3：没有现成的“查找、判重、排序”API

数组只有 `length` 和一个 `clone()` 之类的少量能力。下面这些操作都要自己写：

- 判断是否包含某个元素
- 查找元素下标
- 去重
- 按 key 找 value
- 动态扩容

### 局限 4：数组的“能力”是固定的

数组就是数组，不能直接表达“这是一个不允许重复的容器”或“这是一个键值对容器”。集合框架用不同的接口把这些语义明确出来，让代码更会表达意图。

> 结论：**数组适合底层、固定长度的存储；集合适合会增删、需要查找/去重/键值映射的业务数据。**

---

## 1.2 集合框架的两条主线

Java 集合框架最上面不是只有一个 `Collection`，而是两条并列的线：

```text
Iterable
└── Collection
    ├── List
    │   ├── ArrayList
    │   └── LinkedList
    │
    └── Set
        └── HashSet

Map
└── HashMap
```

注意：

- `Map` **不是** `Collection` 的子接口。
- `List` 和 `Set` 才是 `Collection` 的两大子接口。
- `ArrayList`、`LinkedList`、`HashSet`、`HashMap` 是具体实现类。

### 为什么 Map 不继承 Collection？

因为 `Collection` 表达的是“一组元素”，而 `Map` 表达的是“一组键值对”。`Map` 的遍历单位是 `key -> value`，不是单个元素。硬把 `Map` 塞进 `Collection` 会让接口语义混乱。

### 接口和实现分开有什么好处？

声明时面向接口，创建时选择实现：

```java
List<String> names = new ArrayList<>();
// 以后如果发现频繁头部插入更合适，可以只改右边：
// List<String> names = new LinkedList<>();
```

只要用的方法在 `List` 接口里，左边就不用动。这就是“面向接口编程”的最基础好处。

---

## 1.3 List、Set、Map 各解决什么问题

| 类型 | 一句话 | 是否允许重复 | 是否有顺序 | 怎么取数据 | 典型场景 |
|---|---|---|---|---|---|
| `List` | 有顺序的一组元素 | 允许 | 有（按插入位置） | 下标 `get(i)` | 名单、成绩列表、待办事项 |
| `Set` | 不重复的一组元素 | 不允许 | 通常不保证 | 遍历 / `contains` | 去重、标签集合、已访问 ID |
| `Map` | 键到值的映射 | key 不重复，value 可重复 | 不保证（`HashMap`） | `get(key)` | 学号→学生、单词→次数、配置项 |

### 用生活场景记

- `List`：排队名单。第 1 个人、第 2 个人有位置含义，同名的人也可以排两次。
- `Set`：进过教室的人的名单。同一个人不管来几次，只记一次；但你不在乎名单顺序。
- `Map`：储物柜。每个柜子有一个编号（key），编号不能重复；不同柜子可以放一样的东西（value 可重复）。

---

## 1.4 一个例子看懂三者差异

```java
import java.util.*;

public class Ch01FrameworkDemo {
    public static void main(String[] args) {
        // 1) 数组：长度固定
        String[] array = {"Alice", "Bob", "Alice"};
        System.out.println("数组长度：" + array.length);

        // 2) List：有顺序、允许重复
        List<String> list = new ArrayList<>();
        list.add("Alice");
        list.add("Bob");
        list.add("Alice");
        System.out.println("List：" + list);          // [Alice, Bob, Alice]

        // 3) Set：不允许重复
        Set<String> set = new HashSet<>();
        set.add("Alice");
        set.add("Bob");
        set.add("Alice");
        System.out.println("Set 大小：" + set.size()); // 2

        // 4) Map：key 唯一
        Map<String, Integer> scores = new HashMap<>();
        scores.put("Alice", 90);
        scores.put("Bob", 85);
        scores.put("Alice", 95);
        System.out.println("Alice 的分数：" + scores.get("Alice")); // 95
        System.out.println("Map 大小：" + scores.size());           // 2
    }
}
```

运行：

```powershell
javac -encoding UTF-8 -d out code\Ch01FrameworkDemo.java
java -cp out Ch01FrameworkDemo
```

可能输出：

```text
数组长度：3
List：[Alice, Bob, Alice]
Set 大小：2
Alice 的分数：95
Map 大小：2
```

> `Set` 的打印顺序可能和添加顺序不同，`Map` 的打印顺序也不保证。这不是 bug，而是 `HashSet` / `HashMap` 的“不保证顺序”。

---

## 1.5 选择数据结构时的三个问题

遇到一个新需求，先问自己：

1. **我需要按下标取第 i 个吗？** 需要 → `List`。
2. **我需要自动去重，或者只关心“在不在”？** 需要 → `Set`。
3. **我需要用某个 key 快速找到对应的 value 吗？** 需要 → `Map`。

再看两个补充问题：

4. 需要保留插入顺序吗？`Set` 用 `LinkedHashSet`，`Map` 用 `LinkedHashMap`。
5. 需要排序吗？`Set` 用 `TreeSet`，`Map` 用 `TreeMap`。

---

## 1.6 常见误区

### 误区 1：`Collection` 包含 `Map`

错。`Map` 和 `Collection` 是并列关系，不是父子关系。

### 误区 2：`Set` 一定“无序”

不准确。`HashSet` 不保证顺序；`LinkedHashSet` 保留插入顺序；`TreeSet` 按大小排序。应该说“`HashSet` 不保证遍历顺序”。

### 误区 3：`List` 只能装一种类型

泛型 `List<String>` 在编译期限制为 `String`，但 `List<Object>` 或原始类型 `List` 可以装不同类型。日常业务应尽量用明确泛型，让编译器帮你检查。

### 误区 4：集合能自动解决所有性能问题

不能。选错结构，数据量一大就会慢。例如用 `LinkedList` 频繁 `get(i)`，复杂度会从 O(1) 变成 O(n)。

---

## 1.7 本章自测

先不运行，写出你的答案：

1. `Map` 是 `Collection` 的子接口吗？
2. `List` 允许重复元素吗？`Set` 呢？
3. 保存“学号 → 学生对象”，首选哪个接口？
4. 保存“今天已经签到过的学号”，首选哪个接口？
5. 保存“按提交顺序排列的作业列表”，首选哪个接口？

参考答案：

1. 不是，`Map` 与 `Collection` 并列。
2. `List` 允许；`Set` 不允许。
3. `Map`。
4. `Set`。
5. `List`。

下一章：[第 2 章 ArrayList](chapter02_ArrayList.md)
