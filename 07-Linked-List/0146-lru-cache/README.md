# 146. LRU Cache

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Hash Map + Doubly Linked List |
| **LeetCode** | [Open problem](https://leetcode.com/problems/lru-cache/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Design a data structure that follows the constraints of a **Least Recently Used (LRU) cache**.

Implement the `LRUCache` class:

	- `LRUCache(int capacity)` Initialize the LRU cache with **positive** size `capacity`.

	- `int get(int key)` Return the value of the `key` if the key exists, otherwise return `-1`.

	- `void put(int key, int value)` Update the value of the `key` if the `key` exists. Otherwise, add the `key-value` pair to the cache. If the number of keys exceeds the `capacity` from this operation, **evict** the least recently used key.

The functions `get` and `put` must each run in `O(1)` average time complexity.

 

**Example 1:**

```
Input
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
Output
[null, null, null, 1, null, -1, null, -1, 3, 4]

Explanation
LRUCache lRUCache = new LRUCache(2);
lRUCache.put(1, 1); // cache is {1=1}
lRUCache.put(2, 2); // cache is {1=1, 2=2}
lRUCache.get(1);    // return 1
lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
lRUCache.get(2);    // returns -1 (not found)
lRUCache.put(4, 4); // LRU key was 1, evicts key 1, cache is {4=4, 3=3}
lRUCache.get(1);    // return -1 (not found)
lRUCache.get(3);    // return 3
lRUCache.get(4);    // return 4
```

 

**Constraints:**

	- `1 <= capacity <= 3000`

	- `0 <= key <= 10^4`

	- `0 <= value <= 10^5`

	- At most `2 * 10^5` calls will be made to `get` and `put`.

---

## Brute Force

Store all key-value pairs in a list and on each get/put scan the list to find the key and update usage order, resulting in O(n) time per operation.

## Intuition

By keeping a **hash map** for O(1) key lookup and a **doubly linked list** to maintain the order of recent usage, we can move nodes to the front instantly. The least recently used item is always at the tail, so eviction is also O(1).

## Optimal Approach

Use a **hash map** that maps keys to nodes of a **doubly linked list**. The list head represents most‑recently used, the tail represents least‑recently used. On get or put, move the accessed node to the head; when capacity is exceeded, remove the tail node.

## Step-by-Step Algorithm

1. Initialize a dummy head and dummy tail and link them; this simplifies insert/delete operations.
2. On **get(key)**: if key not in map return -1; otherwise retrieve the node, **remove** it from its current position and **add** it right after head, then return its value.
3. On **put(key,value)**: if key exists, update its value and move the node to the head. If it does not exist, create a new node, **add** it after head, store it in the map, and increment size.
4. If after insertion size > capacity, **pop** the node just before the tail (the LRU), delete its key from the map, and decrement size.

## Dry Run

- Initialize LRUCache(2) → head<->tail, map={}, size=0
- put(1,1): add node1 after head, map={1:n1}, size=1
- put(2,2): add node2 after head, order head->2->1->tail, map={1:n1,2:n2}, size=2
- get(1): node1 moved to head → order head->1->2->tail, returns 1
- put(3,3): add node3 → order head->3->1->2->tail, size=3>cap so remove tail.prev (node2); map now {1,3}, size=2
- get(2): key 2 not in map → -1
- put(4,4): add node4 → order head->4->3->1->tail, size=3>cap remove node1; map {3,4}, size=2
- get(1): -1
- get(3): move node3 to head → returns 3
- get(4): move node4 to head → returns 4

---

## Code

```python
class LRUCache:
    class Node:
        __slots__ = ('key', 'value', 'prev', 'next')
        def __init__(self, key=0, value=0):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> Node
        # dummy head and tail
        self.head = self.Node()
        self.tail = self.Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def _add_node(self, node):
        """Add node right after head (most recent)."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node):
        """Detach node from the list."""
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    def _move_to_head(self, node):
        """Move existing node to the front (most recent)."""
        self._remove_node(node)
        self._add_node(node)

    def _pop_tail(self):
        """Remove and return the least recently used node (just before tail)."""
        node = self.tail.prev
        self._remove_node(node)
        return node

    def get(self, key: int) -> int:
        node = self.cache.get(key, None)
        if not node:
            return -1
        # move the accessed node to the head
        self._move_to_head(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        node = self.cache.get(key)
        if node:
            node.value = value
            self._move_to_head(node)
        else:
            new_node = self.Node(key, value)
            self.cache[key] = new_node
            self._add_node(new_node)
            self.size += 1
            if self.size > self.capacity:
                tail = self._pop_tail()
                del self.cache[tail.key]
                self.size -= 1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(1)` | All operations involve only hash map lookups and constant‑time pointer updates. |
| **Space** | `O(capacity)` | We store at most capacity nodes plus the hash map entries. |

## Edge Cases

- Capacity = 1
- Repeated puts on the same key
- Getting a key that was never added
- Putting after cache is full multiple times

---

## Interview Tips

- Clarify that both get and put must be O(1) and ask if a built‑in OrderedDict is allowed (usually not).
- Explain the dummy head/tail trick to avoid null checks when inserting or deleting nodes.
- Mention that the hash map stores references to list nodes, not just values, enabling O(1) moves.
- Discuss how you would handle integer overflow or large inputs, even though Python ints are unbounded.

## Follow-up Questions

- How would you modify the design to support a TTL (time‑to‑live) for each entry?
- Can you make the cache thread‑safe?
- What if we needed to support a “peek‑least‑recently‑used” operation without removal?

## Key Takeaways

- Combine **hash map lookup** with a **doubly linked list** to achieve O(1) ordered‑set behavior.
- Use **dummy head/tail nodes** to simplify edge‑case handling in linked‑list manipulations.
- Always store a reference to the list node in the map when you need O(1) repositioning.

## Related Problems

- 146 LRU Cache
- 155 Min Stack
- 380 Insert Delete GetRandom O(1)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
