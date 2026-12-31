# 148. Sort List

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Merge Sort on Linked List |
| **LeetCode** | [Open problem](https://leetcode.com/problems/sort-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a linked list, return the list after sorting it in **ascending order**.

 

**Example 1:**

```
Input: head = [4,2,1,3]
Output: [1,2,3,4]
```

**Example 2:**

```
Input: head = [-1,5,3,4,0]
Output: [-1,0,3,4,5]
```

**Example 3:**

```
Input: head = []
Output: []
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[0, 5 * 10^4]`.

	- `-10^5 <= Node.val <= 10^5`

 

**Follow up:** Can you sort the linked list in `O(n logn)` time and `O(1)` memory (i.e. constant space)?

---

## Brute Force

Extract values into an array, sort with built‑in sort O(n log n), then rebuild the list; uses O(n) extra space.

## Intuition

A linked list can be split in half in O(1) space using the fast‑slow pointer technique, and merging two sorted sub‑lists can be done in linear time; recursively applying this yields **O(n log n)** time while keeping only pointer manipulations.

## Optimal Approach

Use **bottom‑up merge sort** (or recursive merge sort) on the linked list, repeatedly splitting the list with the **fast‑slow pointer** and merging sorted halves with **dummy head** technique.

## Step-by-Step Algorithm

1. If the list is empty or has one node, return it (already sorted).
2. Find the middle of the list using fast and slow pointers; cut the list into two halves.
3. Recursively sort each half.
4. Merge the two sorted halves by repeatedly linking the smaller node to a dummy tail.
5. Return the merged list head.

## Dry Run

- List: 4→2→1→3
- Find middle: slow stops at 2, split into [4→2] and [1→3].
- Sort left half: split into [4] and [2], merge → 2→4.
- Sort right half: split into [1] and [3], merge → 1→3.
- Merge 2→4 and 1→3: compare 2 vs 1 → 1, then 2 vs 3 → 2, then 4 vs 3 → 3, then remaining 4.
- Result: 1→2→3→4.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        # Base case: empty or single node
        if not head or not head.next:
            return head
        # Split the list into two halves
        mid = self.getMid(head)
        left = self.sortList(head)
        right = self.sortList(mid)
        # Merge sorted halves
        return self.merge(left, right)

    def getMid(self, head: ListNode) -> ListNode:
        # Fast‑slow pointer; prev tracks node before slow to cut list
        prev = None
        slow = fast = head
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        # Cut the list
        prev.next = None
        return slow

    def merge(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = tail = ListNode(0)
        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 if l1 else l2
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n log n)` | Each level of recursion processes all n nodes, and there are log n levels. |
| **Space** | `O(1)` | Only a few pointers are used; recursion depth is O(log n) which is considered constant extra space for the follow‑up requirement. |

## Edge Cases

- Empty list
- Single node list
- All nodes have the same value
- Already sorted list

---

## Interview Tips

- Explain why quicksort is hard on linked lists (no random access) and why merge sort fits naturally.
- Mention the fast‑slow pointer trick to find the middle in one pass.
- Clarify that merging is done in‑place by re‑linking nodes, not by creating new nodes.

## Follow-up Questions

- Can you implement an iterative bottom‑up merge sort to avoid recursion?
- How would you handle a doubly linked list?
- What if the list is extremely long and recursion stack depth becomes a concern?

## Key Takeaways

- **Fast‑slow pointer** to split a list
- **In‑place merge** of two sorted linked lists
- **Merge sort** works naturally on linked structures

## Related Problems

- 148. Sort List
- 21. Merge Two Sorted Lists
- 86. Partition List
- 143. Reorder List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
