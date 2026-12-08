# 第 4 章　HashSet：自动去重的集合

> 本章目标：理解 `HashSet` 的“元素唯一、不保证顺序”，掌握 `add` 的返回值、`contains` 和遍历，并知道它为什么底层依赖 `HashMap`。
>
> 配套示例：[code/Ch04HashSetDemo.java](code/Ch04HashSetDemo.java)

---

## 4.1 先看现象：加三次，只剩两个

```java
import java.util.HashSet;
import java.util.Set;

Set<String> names = new HashSet<>();
names.add("Alice");
names.add("Bob");
names.add("Alice");

System.out.println(names);       // 可能是 [Alice, Bob]
System.out.println(names.size()); // 2
```

为什么？

- 第一次 `add("Alice")`：集合里没有，加入成功，返回 `true`。
- 第二次 `add("Bob")`：加入成功，返回 `true`。
- 第三次 `add("Alice")`：集合里已经有相等的元素，拒绝加入，返回 `false`。

`Set` 的语义就是“不重复的集合”。重复添加不会报错，只是**不产生新元素**。

---

## 4.2 Set 的三个核心特征

| 特征 | 含义 |
|---|---|
| 不允许重复 | 两个 `equals` 返回 `true` 的元素只保留一个 |
| 不保证顺序 | `HashSet` 的遍历顺序和添加顺序通常不同 |
| 擅长成员判断 | `contains` 平均 O(1) |

### “不保证顺序”到底是什么意思？

不是“随机”，也不是“每次都变”。它是说：**API 不承诺顺序**，具体顺序取决于哈希值和内部桶的位置。你不应该写依赖顺序的代码。

```java
Set<String> set = new HashSet<>();
set.add("Tom");
set.add("Alice");
set.add("Bob");

// 不要假设一定打印 [Tom, Alice, Bob]
System.out.println(set);
```

如果业务需要顺序：

- 保留插入顺序 → `LinkedHashSet`
- 按大小排序 → `TreeSet`

---

## 4.3 常用操作

| 操作 | 方法 | 说明 |
|---|---|---|
| 添加 | `add(e)` | 已存在返回 `false` |
| 删除 | `remove(e)` | 存在并删除返回 `true` |
| 是否包含 | `contains(e)` | 平均 O(1) |
| 大小 | `size()` | 元素个数 |
| 是否为空 | `isEmpty()` | — |
| 清空 | `clear()` | — |
| 遍历 | foreach / 迭代器 | 顺序不保证 |

### 完整示例

```java
import java.util.HashSet;
import java.util.Set;

public class Ch04HashSetDemo {
    public static void main(String[] args) {
        Set<String> names = new HashSet<>();

        System.out.println(names.add("Alice"));   // true
        System.out.println(names.add("Bob"));     // true
        System.out.println(names.add("Alice"));   // false，重复

        System.out.println("大小：" + names.size());          // 2
        System.out.println("包含 Bob？" + names.contains("Bob")); // true
        System.out.println("删除 Bob：" + names.remove("Bob"));   // true
        System.out.println("删除 Bob：" + names.remove("Bob"));   // false

        names.add("Carol");
        for (String name : names) {
            System.out.println("遍历：" + name);
        }
    }
}
```

运行：

```powershell
javac -encoding UTF-8 -d out code\Ch04HashSetDemo.java
java -cp out Ch04HashSetDemo
```

---

## 4.4 为什么底层基于 HashMap？

`HashSet` 的源码里维护了一个 `HashMap`：

```java
// 简化示意，不是完整源码
private transient HashMap<E, Object> map;
private static final Object PRESENT = new Object();

public boolean add(E e) {
    return map.put(e, PRESENT) == null;
}
```

可以把它想成：

- `HashSet` 的每个元素，都是 `HashMap` 的一个 **key**；
- value 统一放一个占位对象 `PRESENT`；
- 因为 `HashMap` 的 key 不允许重复，所以 `HashSet` 自动去重；
- `add` 返回 `true`，表示这个 key 之前不存在；返回 `false`，表示已存在。

这也解释了为什么 `HashSet` 的查找平均是 O(1)：它复用了 `HashMap` 的哈希查找。

> 今天只需要理解这层关系，不需要背源码。底层扩容、树化（红黑树）可以以后再看。

---

## 4.5 自定义对象去重：`equals` 和 `hashCode`

`String`、`Integer` 这些类已经正确实现了 `equals` 和 `hashCode`，所以直接放进 `HashSet` 就能去重。

但如果你自己写一个类，只重写 `equals` 不重写 `hashCode`，`HashSet` 可能“认不出”两个内容相同的对象。

```java
import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

class Student {
    private final String id;

    Student(String id) {
        this.id = id;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Student)) return false;
        Student other = (Student) o;
        return Objects.equals(id, other.id);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }
}

public class HashSetObjectDemo {
    public static void main(String[] args) {
        Set<Student> set = new HashSet<>();
        set.add(new Student("001"));
        set.add(new Student("001"));   // 内容相同
        System.out.println(set.size()); // 1
    }
}
```

规则：

- `equals` 相等的两个对象，`hashCode` 必须相等；
- `hashCode` 相等的两个对象，`equals` 不一定相等（哈希碰撞）；
- 放进 `HashSet` / 作为 `HashMap` key 的对象，**不要在中途修改参与 hashCode 的字段**，否则会“找不到自己”。

> 初学阶段先把 `String`、`Integer` 用熟；自定义对象去重是进阶点，知道有这回事即可。

---

## 4.6 常见坑

### 坑 1：依赖 HashSet 的遍历顺序

错误：

```java
Set<String> set = new HashSet<>();
set.add("first");
set.add("second");
// 不要假设 set.iterator().next() 一定是 "first"
```

需要顺序就用 `LinkedHashSet`。

### 坑 2：以为 `add` 重复会报错

不会。重复添加只是返回 `false`，集合不变。

### 坑 3：遍历时直接删除

和 `ArrayList` 一样，foreach 中直接 `set.remove(...)` 可能抛 `ConcurrentModificationException`。用 `Iterator.remove()` 或 `removeIf`。

### 坑 4：把可变对象放进 Set 后修改它

如果修改的字段参与了 `hashCode`，对象所在的桶可能变化，`contains` 会找不到它。把作为 key/元素的字段设计成不可变，或者修改后先删除再重新加入。

---

## 4.7 本章自测

1. `HashSet` 允许重复元素吗？
2. `add` 返回 `false` 代表什么？
3. `HashSet` 的遍历顺序和添加顺序一定一致吗？
4. `HashSet` 底层主要依赖哪个类？
5. 自定义对象放进 `HashSet` 去重，通常要重写哪两个方法？
6. 需要“去重但保留插入顺序”，用哪个类？

参考答案：

1. 不允许。
2. 元素已存在，本次没有加入。
3. 不一定，API 不保证顺序。
4. `HashMap`。
5. `equals` 和 `hashCode`。
6. `LinkedHashSet`。

下一章：[第 5 章 HashMap](chapter05_HashMap.md)
