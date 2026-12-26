# 876. Middle of the Linked List

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (Fast and Slow) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/middle-of-the-linked-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a singly linked list, return the middle node of the linked list.

If there are two middle nodes, return **the second middle** node.

 

**Example 1:**

```
Input: head = [1,2,3,4,5]
Output: [3,4,5]
Explanation: The middle node of the list is node 3.
```

**Example 2:**

```
Input: head = [1,2,3,4,5,6]
Output: [4,5,6]
Explanation: Since the list has two middle nodes with values 3 and 4, we return the second one.
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[1, 100]`.

	- `1 <= Node.val <= 100`

---

## Brute Force

Traverse the list to count its length, then traverse again to the middle; O(n) time and O(1) space.

## Intuition

By moving one pointer twice as fast as the other, the slower pointer will have covered exactly half the distance when the fast pointer reaches the end, landing on the middle node.

## Optimal Approach

Use the **two‑pointer** technique: a **slow** pointer advances one step each iteration while a **fast** pointer advances two steps.

## Step-by-Step Algorithm

1. Initialize **slow** and **fast** to the head of the list.
2. Loop while **fast** and **fast.next** are not null:
3.  Move **slow** one node forward.
4.  Move **fast** two nodes forward.
5. When the loop ends, **slow** points to the required middle node; return it.

## Dry Run

- List: 1→2→3→4→5
- Start: slow=1, fast=1
- Iter1: slow=2, fast=3
- Iter2: slow=3, fast=5
- Iter3: fast.next is null → stop, slow=3 (second middle for even length).

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        # Initialize two pointers at the head
        slow = fast = head
        # Move fast two steps and slow one step each iteration
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # When fast reaches the end, slow is at the middle (second middle if even)
        return slow
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited at most once by the fast pointer. |
| **Space** | `O(1)` | Only a constant number of pointers are used. |

## Edge Cases

- Single node list – returns the head.
- Two nodes – returns the second node as per problem statement.

---

## Interview Tips

- Explain why the fast pointer moves two steps to guarantee the slow pointer lands on the second middle for even lengths.
- Mention that the algorithm works in one pass, which is optimal for linked lists.
- Clarify that no extra data structures are needed, keeping space O(1).

## Follow-up Questions

- How would you modify the solution to return the first middle node instead?
- Can you solve it without using a fast pointer, e.g., by counting nodes first?

## Key Takeaways

- **Two‑pointer** technique is useful for finding middle, cycle detection, and palindrome checks.
- **Fast/slow** pointers give a one‑pass solution for many linked‑list problems.

## Related Problems

- Linked List Cycle II
- Palindrome Linked List
- Remove Nth Node From End of List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
