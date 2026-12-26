# 83. Remove Duplicates from Sorted List

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a sorted linked list, delete all duplicates such that each element appears only once. Return the linked list **sorted** as well.

 

**Example 1:**

```
Input: head = [1,1,2]
Output: [1,2]
```

**Example 2:**

```
Input: head = [1,1,2,3,3]
Output: [1,2,3]
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[0, 300]`.

	- `-100 <= Node.val <= 100`

	- The list is guaranteed to be **sorted** in ascending order.

---

## Brute Force

Iterate through the list and for each node scan ahead to skip all nodes with the same value, resulting in O(n^2) time in the worst case.

## Intuition

Because the list is **sorted**, duplicate values appear consecutively. By keeping a pointer to the current unique node and comparing it with its next node, we can remove duplicates in a single linear pass.

## Optimal Approach

Use the **two‑pointer** technique (one pointer for the current unique node, another implicitly as its next) and modify the `next` links in‑place.

## Step-by-Step Algorithm

1. Initialize a pointer `curr` to `head`.
2. While `curr` is not null and `curr.next` exists, compare `curr.val` with `curr.next.val`.
3. If they are equal, bypass the duplicate by setting `curr.next = curr.next.next`.
4. Otherwise, move `curr` forward to `curr.next`.
5. Continue until the end of the list is reached and return the original `head`.

## Dry Run

- List: 1→1→2→3→3
- curr at first 1, next also 1 → duplicate, skip second 1 (curr.next now points to 2).
- curr still at first 1, next is 2 → values differ, move curr to 2.
- curr at 2, next is 3 → differ, move curr to first 3.
- curr at first 3, next is second 3 → duplicate, skip second 3 (curr.next becomes null).
- Traversal ends, resulting list 1→2→3.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode) -> ListNode:
        """Remove duplicates from a sorted singly linked list.
        Returns the head of the modified list.
        """
        curr = head
        while curr and curr.next:
            if curr.val == curr.next.val:
                # Skip the duplicate node
                curr.next = curr.next.next
            else:
                # Move to next distinct node
                curr = curr.next
        return head
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited at most once. |
| **Space** | `O(1)` | Only a constant number of pointers are used, modifications are in‑place. |

## Edge Cases

- Empty list (head is None)
- Single‑node list
- All nodes have the same value
- No duplicates at all

---

## Interview Tips

- State that the list is sorted, so duplicates are adjacent, which enables a linear solution.
- Mention that you will modify the list in‑place to achieve O(1) extra space.
- Clarify that you only need to adjust `next` pointers, no new nodes are created.
- If asked, discuss how to handle a head that itself is a duplicate (the algorithm naturally handles it).

## Follow-up Questions

- Can you solve it recursively?
- How would you adapt the solution if the list were not sorted?
- What if you needed to remove all nodes that have duplicates, leaving only distinct numbers?

## Key Takeaways

- When data is **sorted**, adjacent duplicates can be removed with a simple **two‑pointer** scan.
- In‑place pointer manipulation yields **O(1)** extra space for linked‑list problems.

## Related Problems

- Remove Duplicates from Sorted List II
- Delete Node in a Linked List
- Merge Two Sorted Lists
- Linked List Cycle

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
