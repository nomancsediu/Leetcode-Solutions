# 328. Odd Even Linked List

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (odd/even re-linking) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/odd-even-linked-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a singly linked list, group all the nodes with odd indices together followed by the nodes with even indices, and return the reordered list.

The **first** node is considered **odd**, and the **second** node is **even**, and so on.

Note that the relative order inside both the even and odd groups should remain as it was in the input.

You must solve the problem in `O(1)` extra space complexity and `O(n)` time complexity.

 

**Example 1:**

```
Input: head = [1,2,3,4,5]
Output: [1,3,5,2,4]
```

**Example 2:**

```
Input: head = [2,1,3,5,6,4,7]
Output: [2,3,6,7,1,5,4]
```

 

**Constraints:**

	- The number of nodes in the linked list is in the range `[0, 10^4]`.

	- `-10^6 <= Node.val <= 10^6`

---

## Brute Force

Traverse the list, copy odd‑indexed nodes into one list and even‑indexed nodes into another, then concatenate; uses O(n) extra space for new nodes.

## Intuition

By maintaining two pointers—one for the odd chain and one for the even chain—we can splice the original list in‑place, preserving relative order while separating odd and even positions.

## Optimal Approach

Use **two pointers** to build two sub‑lists (odd and even) by rewiring the next pointers, then link the odd tail to the even head.

## Step-by-Step Algorithm

1. If the list is empty or has one node, return head.
2. Initialize **odd** = head and **even** = head.next; store **even_head** = even for later connection.
3. Iterate while even and even.next exist:
4.   Set odd.next = even.next (next odd node) and move odd = odd.next.
5.   Set even.next = odd.next (next even node) and move even = even.next.
6. After the loop, connect odd.next = even_head to place the even sub‑list after the odd sub‑list.
7. Return the original head as the new reordered list.

## Dry Run

- Input: 1→2→3→4→5
- odd=1, even=2, even_head=2
- Iteration1: odd.next=3, odd=3; even.next=4, even=4
- Iteration2: odd.next=5, odd=5; even.next=None, even=None
- Connect odd.next (5.next) = even_head (2)
- Result: 1→3→5→2→4

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def oddEvenList(self, head: ListNode) -> ListNode:
        # Edge cases: empty list or single node
        if not head or not head.next:
            return head
        # Initialize pointers for odd and even sub‑lists
        odd = head
        even = head.next
        even_head = even  # remember start of even list
        # Rewire nodes until we reach the end of either sub‑list
        while even and even.next:
            odd.next = even.next   # next odd node
            odd = odd.next         # move odd pointer
            even.next = odd.next   # next even node
            even = even.next       # move even pointer
        # Append even list after odd list
        odd.next = even_head
        return head
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited a constant number of times. |
| **Space** | `O(1)` | Only a few pointer variables are used; the list is rearranged in place. |

## Edge Cases

- Empty list
- Single node list
- Two node list
- All nodes have the same value

---

## Interview Tips

- Clarify that node indices start at 1 (first node is odd).
- Explain why we keep a reference to the head of the even list before re‑linking.
- Mention that we must stop when even or even.next is null to avoid dereferencing None.
- State the space complexity explicitly and why no extra list is created.

## Follow-up Questions

- How would you modify the algorithm to group nodes by value parity instead of index parity?
- Can you do the same reordering for a doubly linked list?
- What if you need to preserve the original list and return a new reordered list?

## Key Takeaways

- **Two‑pointer re‑linking** is useful for in‑place list partitioning.
- Keeping a **stable head reference** (even_head) allows easy concatenation after separation.
- Always check loop conditions to avoid null‑pointer errors in linked‑list manipulations.

## Related Problems

- Reverse Linked List
- Merge Two Sorted Lists
- Partition List
- Linked List Cycle

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
