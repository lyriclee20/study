# 第 3 章　LinkedList：双向链表与双端队列

> 本章目标：理解 `LinkedList` 的节点结构，掌握它在头部/尾部操作的优势，能用它作为 `Deque`，并说清楚“什么时候它反而不如 ArrayList”。
>
> 配套示例：[code/Ch03LinkedListDemo.java](code/Ch03LinkedListDemo.java)

---

## 3.1 先建立画面：双向链表

`ArrayList` 像一排连续的格子；`LinkedList` 像一串用绳子连起来的珠子，每个节点都知道自己的前一个和后一个。

```text
        first                                             last
          ↓                                                  ↓
      +------+------+      +------+------+      +------+------+
      | prev |      | ---> | prev |      | ---> | prev |      |
      | data | "A"  |      | data | "B"  |      | data | "C"  |
      | next |      | <--- | next |      | <--- | next |      |
      +------+------+      +------+------+      +------+------+
```

每个节点（Node）大致包含：

```java
class Node<E> {
    E item;
    Node<E> prev;
    Node<E> next;
}
```

因此：

- 在**已经拿到节点**的情况下，插入/删除只需要改几个引用，O(1)。
- 但想按索引 `get(5)`，链表没有“下标直接定位”的能力，只能从头或从尾一个个走，O(n)。
- 每个节点还要多存 `prev` 和 `next` 两个引用，内存开销比 `ArrayList` 大。

> 这就是为什么“LinkedList 插入删除一定快”是错的：**定位节点本身可能很慢**。

---

## 3.2 创建与八个常用操作

```java
import java.util.LinkedList;
import java.util.List;

List<String> names = new LinkedList<>();
```

虽然左边可以写 `List`，但如果你想用 `addFirst`、`addLast` 这些方法，左边要写 `LinkedList` 或 `Deque`。

```java
import java.util.LinkedList;

public class Ch03LinkedListDemo {
    public static void main(String[] args) {
        LinkedList<String> names = new LinkedList<>();

        names.add("Alice");
        names.add("Bob");
        names.add("Carol");
        System.out.println("初始：" + names);              // [Alice, Bob, Carol]

        names.addFirst("Tom");                           // 头部添加
        names.addLast("Jack");                           // 尾部添加
        System.out.println("两端添加：" + names);           // [Tom, Alice, Bob, Carol, Jack]

        System.out.println("第一个：" + names.getFirst());  // Tom
        System.out.println("最后一个：" + names.getLast()); // Jack
        System.out.println("按索引取：" + names.get(2));    // Bob

        names.removeFirst();                             // 删除头部
        names.removeLast();                              // 删除尾部
        System.out.println("两端删除：" + names);           // [Alice, Bob, Carol]

        names.set(1, "Bobby");                           // 按索引修改
        System.out.println("修改后：" + names);             // [Alice, Bobby, Carol]

        for (String name : names) {
            System.out.println("遍历：" + name);
        }
    }
}
```

运行：

```powershell
javac -encoding UTF-8 -d out code\Ch03LinkedListDemo.java
java -cp out Ch03LinkedListDemo
```

---

## 3.3 作为 Deque：当队列/栈用

`LinkedList` 实现了 `Deque`（double-ended queue，双端队列），所以它可以在两端高效进出。

```java
import java.util.Deque;
import java.util.LinkedList;

Deque<String> queue = new LinkedList<>();

queue.offerLast("A");      // 入队尾
queue.offerLast("B");
queue.offerFirst("VIP");   // 插队头

System.out.println(queue);              // [VIP, A, B]
System.out.println(queue.peekFirst());  // VIP
System.out.println(queue.pollFirst());  // VIP，取出并删除
System.out.println(queue);              // [A, B]
```

常用方法对照：

| 意图 | 抛异常版本 | 返回特殊值版本 |
|---|---|---|
| 头部添加 | `addFirst(e)` | `offerFirst(e)` |
| 尾部添加 | `addLast(e)` | `offerLast(e)` |
| 查看头部 | `getFirst()` | `peekFirst()` |
| 查看尾部 | `getLast()` | `peekLast()` |
| 删除头部 | `removeFirst()` | `pollFirst()` |
| 删除尾部 | `removeLast()` | `pollLast()` |

区别：

- `getFirst()` 在空列表时抛 `NoSuchElementException`；
- `peekFirst()` 在空列表时返回 `null`。

> 实际开发中，如果只是当队列用，`ArrayDeque` 通常比 `LinkedList` 更合适（更快、内存更省）。`LinkedList` 的优势是“既是 List 又是 Deque”。

---

## 3.4 ArrayList vs LinkedList

| 比较 | ArrayList | LinkedList |
|---|---|---|
| 底层结构 | 动态数组 | 双向链表 |
| 按索引访问 `get(i)` | 快，O(1) | 慢，O(n) |
| 尾部添加 | 通常快，均摊 O(1) | 快，O(1) |
| 头部插入/删除 | 慢，O(n) | 快，O(1) |
| 中间插入/删除 | 需要移动元素，O(n) | 已定位节点后 O(1)，但定位仍是 O(n) |
| 内存开销 | 相对较小 | 每个节点额外存 prev/next，开销较大 |
| 实现接口 | `List` | `List`、`Deque` |
| 适合 | 查询多、尾部添加多 | 两端操作多、当队列用 |

### 关键提醒

不要背“LinkedList 插入删除比 ArrayList 快”。正确的说法是：

- 如果你**已经通过迭代器走到了插入位置**，`LinkedList` 的插入是 O(1)；
- 如果你用 `list.add(5000, e)` 或 `list.get(5000)`，`LinkedList` 需要先从头走 5000 步，整体仍是 O(n)，而且常数通常比 `ArrayList` 的数组移动更大；
- 所以“按索引中间插入”这个常见场景，`ArrayList` 往往并不慢，甚至更快。

---

## 3.5 常见坑

### 坑 1：用 for + get(i) 遍历 LinkedList

```java
// 不推荐：每次 get(i) 都从头走，整体 O(n²)
for (int i = 0; i < list.size(); i++) {
    System.out.println(list.get(i));
}
```

改成 foreach 或迭代器：

```java
for (String s : list) {
    System.out.println(s);
}
```

### 坑 2：以为 `LinkedList` 一定省内存

它每个节点都要存两个引用，节点对象本身还有对象头。元素少时，`ArrayList` 通常更省。

### 坑 3：空列表调用 `getFirst()` / `removeFirst()`

会抛 `NoSuchElementException`。不确定是否为空时，用 `peekFirst()` / `pollFirst()`，或者先判断 `isEmpty()`。

### 坑 4：`LinkedList` 不是线程安全的

多线程读写要额外同步，或者用 `Collections.synchronizedList` / `CopyOnWriteArrayList` 等。目前先知道这一点即可。

---

## 3.6 本章自测

1. `LinkedList` 的 `get(100)` 为什么慢？
2. `LinkedList` 实现了哪两个重要接口？
3. `peekFirst()` 和 `getFirst()` 在空列表上有什么区别？
4. 什么时候 `LinkedList` 的插入/删除才真正体现优势？
5. 只是当队列用，通常更推荐哪个类？

参考答案：

1. 链表不能下标定位，需要从头或尾逐个走，O(n)。
2. `List` 和 `Deque`。
3. `peekFirst()` 返回 `null`；`getFirst()` 抛 `NoSuchElementException`。
4. 已经定位到节点，或只在头尾操作时。
5. `ArrayDeque`。

下一章：[第 4 章 HashSet](chapter04_HashSet.md)
