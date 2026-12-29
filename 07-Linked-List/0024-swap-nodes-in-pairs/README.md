# 24. Swap Nodes in Pairs

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Iterative pointer manipulation |
| **LeetCode** | [Open problem](https://leetcode.com/problems/swap-nodes-in-pairs/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)

 

**Example 1:**

**Input:** head = [1,2,3,4]

**Output:** [2,1,4,3]

**Explanation:**

**Example 2:**

**Input:** head = []

**Output:** []

**Example 3:**

**Input:** head = [1]

**Output:** [1]

**Example 4:**

**Input:** head = [1,2,3]

**Output:** [2,1,3]

 

**Constraints:**

	- The number of nodes in the list is in the range `[0, 100]`.

	- `0 <= Node.val <= 100`

---

## Brute Force

Traverse the list and for each pair create new nodes with swapped values, which uses O(n) time and O(n) extra space for new nodes.

## Intuition

By **relinking** the next pointers of each adjacent pair we can swap them in‑place. A dummy head simplifies handling the first pair and maintains a stable entry point.

## Optimal Approach

Use **iterative traversal** with a dummy node and three pointers (prev, first, second) to **relink** pairs in O(1) extra space.

## Step-by-Step Algorithm

1. **Create** a dummy node pointing to head.
2. **Initialize** prev = dummy.
3. While there are at least two nodes ahead:
4. **Identify** first = prev.next and second = first.next.
5. **Rewire**: prev.next = second, first.next = second.next, second.next = first.
6. **Move** prev to first (the new tail of the swapped pair).
7. Return dummy.next as the new head.

## Dry Run

- List: 1→2→3→4, dummy→1.
- prev=dummy, first=1, second=2.
- Rewire: dummy→2, 1→3, 2→1.
- Move prev to 1; list now 2→1→3→4.
- Next pair: first=3, second=4, rewire similarly.
- Final list: 2→1→4→3.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapPairs(self, head: ListNode) -> ListNode:
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next
            # rewire the pair
            prev.next = second
            first.next = second.next
            second.next = first
            # move prev to the end of the swapped pair
            prev = first
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited a constant number of times. |
| **Space** | `O(1)` | Only a few pointer variables are used regardless of list size. |

## Edge Cases

- Empty list
- Single node list
- Odd number of nodes

---

## Interview Tips

- Explain why swapping values is not allowed and why pointer manipulation is needed.
- Use a dummy node to avoid special‑casing the head.
- Mention that the algorithm works in one pass and uses constant extra space.

## Follow-up Questions

- How would you solve it recursively?
- Can you extend the solution to swap every k nodes?
- What changes if the list is doubly linked?

## Key Takeaways

- **Dummy node** simplifies edge handling.
- **Pointer re‑linking** is a core technique for in‑place list modifications.
- **Iterative vs recursive** trade‑offs for linked‑list problems.

## Related Problems

- Reverse Nodes in k-Group
- Reverse Linked List
- Add Two Numbers
- Merge Two Sorted Lists

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
