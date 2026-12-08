# 第 2 章　ArrayList：会自己长大的动态数组

> 本章目标：掌握 `ArrayList` 的创建、增删改查、遍历，理解它的底层是动态数组，以及 `remove` 两个重载的区别。
>
> 配套示例：[code/Ch02ArrayListDemo.java](code/Ch02ArrayListDemo.java)

---

## 2.1 先建立画面：动态数组

`ArrayList` 内部还是一个数组，只是它帮你做了三件事：

1. 元素满了，自动创建一个更大的数组；
2. 把旧元素复制到新数组；
3. 对外仍然表现成“一个可以不断添加的列表”。

```text
内部数组（容量 4）：
索引：   0      1      2      3
      +------+------+------+------+
      | 10   | 20   | 30   | 40   |
      +------+------+------+------+
size = 4

再 add(50) 时容量不够：
      +------+------+------+------+------+------+------+------+
      | 10   | 20   | 30   | 40   | 50   |      |      |      |
      +------+------+------+------+------+------+------+------+
size = 5，容量可能扩到 8
```

几个关键词：

- **有序**：按添加顺序保存，索引从 0 开始。
- **可重复**：可以放两个 `"Alice"`。
- **按索引访问快**：`get(i)` 直接定位数组下标，O(1)。
- **中间插入/删除慢**：需要移动后面的元素，O(n)。
- **尾部添加通常快**：不扩容时 O(1)，扩容时那一次是 O(n)。

---

## 2.2 创建 ArrayList

```java
import java.util.ArrayList;
import java.util.List;

List<String> names = new ArrayList<>();
```

推荐左边写接口 `List`，右边写实现 `ArrayList`。这样以后换实现时，左边不用改。

其他创建方式：

```java
// 指定初始容量，减少扩容次数（数据量大时有用）
List<String> a = new ArrayList<>(100);

// 从另一个集合复制
List<String> b = new ArrayList<>(List.of("Alice", "Bob"));

// Java 10+ 的 var（局部变量类型推断）
var c = new ArrayList<String>();
```

> 注意：`new ArrayList<>()` 的 `<>` 叫钻石运算符，编译器会根据左边推断类型。不要写成原始类型 `new ArrayList()`，那样会丢掉泛型检查。

---

## 2.3 八个常用操作

| 操作 | 方法 | 返回值 | 说明 |
|---|---|---|---|
| 添加 | `add(e)` | `boolean` | 加到末尾 |
| 插入 | `add(index, e)` | `void` | 插到指定位置，后面的元素后移 |
| 按索引取 | `get(index)` | `E` | 下标从 0 开始 |
| 按索引改 | `set(index, e)` | `E` | 返回被替换的旧元素 |
| 按对象删 | `remove(Object o)` | `boolean` | 删除第一个相等的元素 |
| 按索引删 | `remove(int index)` | `E` | 返回被删除的元素 |
| 大小 | `size()` | `int` | 元素个数，不是容量 |
| 是否包含 | `contains(Object o)` | `boolean` | 按 `equals` 判断 |

### 完整示例

```java
import java.util.ArrayList;
import java.util.List;

public class Ch02ArrayListDemo {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>();

        names.add("Alice");
        names.add("Bob");
        names.add("Alice");                 // 允许重复

        System.out.println("添加后：" + names);           // [Alice, Bob, Alice]
        System.out.println("第 0 个：" + names.get(0));    // Alice
        System.out.println("大小：" + names.size());       // 3

        names.remove("Bob");                // 按对象删除
        System.out.println("删除 Bob：" + names);         // [Alice, Alice]

        String old = names.set(0, "Tom");   // 把索引 0 改成 Tom
        System.out.println("被替换的旧值：" + old);        // Alice
        System.out.println("修改后：" + names);           // [Tom, Alice]

        System.out.println("包含 Alice？" + names.contains("Alice")); // true
        System.out.println("Alice 的下标：" + names.indexOf("Alice")); // 1
    }
}
```

运行：

```powershell
javac -encoding UTF-8 -d out code\Ch02ArrayListDemo.java
java -cp out Ch02ArrayListDemo
```

---

## 2.4 最容易错的地方：`remove` 有两个重载

`ArrayList` 有两个 `remove`：

```java
E remove(int index);          // 按索引删
boolean remove(Object o);     // 按对象删
```

对于 `List<Integer>`，`remove(1)` 会匹配 `remove(int index)`，删除的是**索引 1**，不是数字 1。

```java
List<Integer> nums = new ArrayList<>(List.of(10, 20, 30));

nums.remove(1);                       // 删除索引 1 的元素 20
System.out.println(nums);             // [10, 30]

nums.remove(Integer.valueOf(10));     // 删除对象 10
System.out.println(nums);             // [30]
```

记忆方法：

- 括号里是 `int` 字面量 → 优先当索引；
- 想按值删除 `Integer`，手动装箱：`remove(Integer.valueOf(x))`；
- 对 `List<String>` 不会有歧义，因为 `String` 不是 `int`。

---

## 2.5 遍历的三种方式

### 方式 1：普通 for + 下标

```java
for (int i = 0; i < names.size(); i++) {
    System.out.println(names.get(i));
}
```

适合需要下标的场景。`ArrayList` 的 `get(i)` 很快，这样写没问题。

### 方式 2：增强 for（foreach）

```java
for (String name : names) {
    System.out.println(name);
}
```

最简洁，适合只读遍历。

### 方式 3：迭代器

```java
Iterator<String> it = names.iterator();
while (it.hasNext()) {
    String name = it.next();
    if (name.equals("Bob")) {
        it.remove();       // 遍历中删除，必须用迭代器
    }
}
```

> 坑：foreach 遍历时直接 `names.remove(...)` 会抛 `ConcurrentModificationException`。要在遍历中删除，用 `Iterator.remove()`，或者用 `removeIf`。

```java
names.removeIf(name -> name.equals("Bob"));   // Java 8+，更简洁
```

---

## 2.6 容量与性能

`ArrayList` 有两个容易混淆的概念：

- `size()`：当前有几个元素；
- 容量（capacity）：内部数组能装几个，不直接对外暴露。

添加元素时，如果容量不够，会扩容并复制旧数组。频繁扩容有成本，所以：

- 大致知道元素个数时，可以 `new ArrayList<>(expectedSize)`；
- 不要把它当成“容量就是 size”；
- 尾部 `add` 平均是 O(1)，中间 `add(index, e)` 是 O(n)。

| 操作 | 复杂度 | 原因 |
|---|---|---|
| `get(i)` / `set(i, e)` | O(1) | 数组下标直接访问 |
| 尾部 `add(e)` | 均摊 O(1) | 偶尔扩容复制 |
| 中间 `add(i, e)` | O(n) | 后面元素后移 |
| `remove(i)` | O(n) | 后面元素前移 |
| `contains(o)` | O(n) | 从头到尾按 `equals` 比较 |

---

## 2.7 什么时候用 ArrayList

适合：

- 需要按位置访问；
- 主要是尾部添加；
- 需要遍历；
- 允许重复；
- 数据量中等，读多写少。

不太适合：

- 频繁在头部插入/删除（用 `LinkedList` 或 `ArrayDeque`）；
- 需要自动去重（用 `Set`）；
- 需要按 key 查找（用 `Map`）。

---

## 2.8 本章自测

1. `ArrayList` 的 `size()` 和容量是一回事吗？
2. `list.add(2, "X")` 的时间复杂度是多少？为什么？
3. `List<Integer> list = new ArrayList<>(List.of(5, 6, 7)); list.remove(1);` 后剩什么？
4. 想在 foreach 中删除元素，应该怎么做？
5. `ArrayList` 允许重复元素吗？

参考答案：

1. 不是。`size()` 是元素个数；容量是内部数组长度，不直接暴露。
2. O(n)。索引 2 及之后的元素都要后移。
3. `[5, 7]`，删除的是索引 1 的元素 6。
4. 用 `Iterator.remove()` 或 `removeIf`，不要直接调用 `list.remove`。
5. 允许。

下一章：[第 3 章 LinkedList](chapter03_LinkedList.md)
