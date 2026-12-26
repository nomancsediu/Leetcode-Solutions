# 141. Linked List Cycle

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (Floyd’s Tortoise and Hare) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/linked-list-cycle/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given `head`, the head of a linked list, determine if the linked list has a cycle in it.

There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the `next` pointer. Internally, `pos` is used to denote the index of the node that tail's `next` pointer is connected to. **Note that `pos` is not passed as a parameter**.

Return `true` if there is a cycle in the linked list. Otherwise, return `false`.

 

**Example 1:**

```
Input: head = [3,2,0,-4], pos = 1
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).
```

**Example 2:**

```
Input: head = [1,2], pos = 0
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 0th node.
```

**Example 3:**

```
Input: head = [1], pos = -1
Output: false
Explanation: There is no cycle in the linked list.
```

 

**Constraints:**

	- The number of the nodes in the list is in the range `[0, 10^4]`.

	- `-10^5 <= Node.val <= 10^5`

	- `pos` is `-1` or a **valid index** in the linked-list.

 

**Follow up:** Can you solve it using `O(1)` (i.e. constant) memory?

---

## Brute Force

Traverse the list while storing each visited node in a hash set; if you encounter a node already in the set you have a cycle. Time O(n), space O(n).

## Intuition

If a cycle exists, two pointers moving at different speeds will eventually meet because the faster pointer laps the slower one inside the loop. **Fast** moves two steps, **slow** moves one step, guaranteeing a meeting point when a cycle is present.

## Optimal Approach

Use the **two‑pointer** technique (Floyd’s cycle detection). One pointer advances one node at a time, the other advances two nodes. If they ever point to the same node, a cycle exists; if the fast pointer reaches null, the list terminates.

## Step-by-Step Algorithm

1. Initialize **slow** and **fast** both at **head**.
2. While **fast** and **fast.next** are not null:
3.  Move **slow** one step (**slow = slow.next**).
4.  Move **fast** two steps (**fast = fast.next.next**).
5.  If **slow** is **fast**, return **True** (cycle detected).
6. If the loop ends, return **False** (no cycle).

## Dry Run

- List: 3→2→0→-4→(back to node 2). Start: slow=3, fast=3.
- Iter1: slow→2, fast→0 (two steps). No match.
- Iter2: slow→0, fast→2 (fast jumps from 0→-4→2). No match.
- Iter3: slow→-4, fast→-4 (fast jumps from 2→0→-4). Pointers meet → return True.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        # Edge case: empty list or single node without a loop
        if not head or not head.next:
            return False
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next          # move one step
            fast = fast.next.next     # move two steps
            if slow is fast:
                return True          # pointers met -> cycle
        return False                  # fast reached the end -> no cycle
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited at most a constant number of times by the two pointers. |
| **Space** | `O(1)` | Only two pointer variables are used regardless of list size. |

## Edge Cases

- Empty list (head is None)
- Single node without a cycle
- Single node with a self‑loop
- Very long list without a cycle

---

## Interview Tips

- Clarify that **pos** is not given; you must detect the cycle solely via pointers.
- Explain why the fast pointer moving two steps guarantees detection if a cycle exists.
- Mention that the algorithm works in O(1) extra space, which is the follow‑up requirement.
- If asked, discuss how to find the entry node of the cycle after detection.

## Follow-up Questions

- How would you return the node where the cycle begins?
- Can you modify the algorithm to handle a list with a huge number of nodes where integer overflow might be a concern?
- What if you were allowed O(n) extra space; which alternative would you use?

## Key Takeaways

- **Two‑pointer** technique is powerful for cycle detection in linked structures.
- Floyd’s algorithm provides **O(1)** space and linear time.
- Detecting a cycle is equivalent to checking if two moving pointers ever coincide.

## Related Problems

- Linked List Cycle II
- Remove Linked List Elements
- Intersection of Two Linked Lists
- Reverse Linked List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
