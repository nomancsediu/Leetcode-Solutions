# 143. Reorder List

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Two Pointers + Reverse Linked List |
| **LeetCode** | [Open problem](https://leetcode.com/problems/reorder-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given the head of a singly linked-list. The list can be represented as:

```
L0 → L1 → … → Ln - 1 → Ln
```

Reorder the list to be on the following form:

```
L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
```

You may not modify the values in the list's nodes. Only nodes themselves may be changed.

 

**Example 1:**

```
Input: head = [1,2,3,4]
Output: [1,4,2,3]
```

**Example 2:**

```
Input: head = [1,2,3,4,5]
Output: [1,5,2,4,3]
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[1, 5 * 10^4]`.

	- `1 <= Node.val <= 1000`

---

## Brute Force

Copy nodes into an array, then reorder by index and rebuild the list, O(n) time and O(n) space.

## Intuition

By splitting the list in half, reversing the second half, and then weaving the two halves together, we can achieve the required order **in‑place** without extra storage.

## Optimal Approach

Use **fast/slow pointers** to find the middle, **reverse** the second half, and then **merge** the two lists alternately.

## Step-by-Step Algorithm

1. **Find middle**: advance fast two steps and slow one step until fast reaches the end.
2. **Split** the list at the middle node.
3. **Reverse** the second half using iterative pointer reversal.
4. **Merge** the two halves by alternating nodes from the first and reversed second half.

## Dry Run

- List: 1→2→3→4→5
- Fast/slow find middle → slow stops at 3, split after 3: first=1→2→3, second=4→5
- Reverse second → 5→4
- Merge: 1→5→2→4→3

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode) -> None:
        if not head or not head.next:
            return
        # 1. Find middle (slow will point to middle for odd, first of second half for even)
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        # 2. Split and reverse second half
        second = slow.next
        slow.next = None  # break the list
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        second = prev  # head of reversed second half
        # 3. Merge first and reversed second alternately
        first = head
        while second:
            # store next pointers
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            # move forward
            first, second = tmp1, tmp2
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each step traverses the list a constant number of times. |
| **Space** | `O(1)` | All operations are done by re‑linking existing nodes. |

## Edge Cases

- Single node list
- Two node list
- Even vs odd length lists

---

## Interview Tips

- Explain why we need to reverse the second half before merging.
- Clarify handling of odd length where the middle node stays at the end of the merged list.
- Mention that we must break the list after the middle to avoid cycles.

## Follow-up Questions

- Can you reorder the list using O(n) extra space?
- How would you modify the algorithm to work with a doubly linked list?
- What if you need to restore the original order after reordering?

## Key Takeaways

- **Fast/slow pointers** to locate the midpoint.
- **In‑place reversal** of a linked list.
- **Alternate merging** of two lists.

## Related Problems

- Reverse Linked List
- Merge Two Sorted Lists
- Linked List Cycle II
- Palindrome Linked List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
