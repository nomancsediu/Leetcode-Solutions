# 25. Reverse Nodes in k-Group

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Linked List |
| **Pattern** | Reverse in groups (linked list) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/reverse-nodes-in-k-group/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a linked list, reverse the nodes of the list `k` at a time, and return the modified list.

`k` is a positive integer and is less than or equal to the length of the linked list. If the number of nodes is not a multiple of `k` then left-out nodes, in the end, should remain as it is.

You may not alter the values in the list's nodes, only nodes themselves may be changed.

 

**Example 1:**

```
Input: head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]
```

**Example 2:**

```
Input: head = [1,2,3,4,5], k = 3
Output: [3,2,1,4,5]
```

 

**Constraints:**

	- The number of nodes in the list is `n`.

	- `1 <= k <= n <= 5000`

	- `0 <= Node.val <= 1000`

 

**Follow-up:** Can you solve the problem in `O(1)` extra memory space?

---

## Brute Force

Traverse the list and for each group of k nodes copy values into an array, reverse the array, and rewrite node values; O(n*k) time and O(k) extra space.

## Intuition

By **reversing pointers** of each contiguous block of k nodes in place, we can achieve the desired order without extra storage; the rest of the list stays linked through the next block's head.

## Optimal Approach

Use **iterative pointer manipulation** with a dummy head, locate each k‑node segment, reverse it by standard in‑place reversal, then reconnect to the previous part.

## Step-by-Step Algorithm

1. Create a dummy node pointing to head to simplify edge handling.
2. Iterate to find the kth node from the current start; if fewer than k nodes remain, stop.
3. Reverse the k nodes between start and kth node using three‑pointer technique.
4. Connect the reversed segment back to the previous part and move the start pointer to the next segment.
5. Repeat until the list end is reached.

## Dry Run

- List: 1→2→3→4→5, k=2. Dummy→1. Find kth (2). Reverse 1,2 → 2→1. Connect dummy→2, tail(1) points to 3. Move start to 3.
- Next segment: find kth (4). Reverse 3,4 → 4→3. Connect 1→4, tail(3) points to 5. No full group left, stop. Result: 2→1→4→3→5.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        # dummy simplifies edge cases
        dummy = ListNode(0)
        dummy.next = head
        group_prev = dummy
        while True:
            # find the kth node from group_prev
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next = kth.next
            # reverse the group
            prev, cur = kth.next, group_prev.next
            while cur != group_next:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            # reconnect reversed group
            tmp = group_prev.next  # new tail after reversal
            group_prev.next = kth
            group_prev = tmp
        # unreachable
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited a constant number of times during group detection and reversal. |
| **Space** | `O(1)` | Only a few pointer variables are used regardless of list size. |

## Edge Cases

- Empty list
- k equals 1 (no change)
- k equals length of list (full reversal)
- Number of nodes not a multiple of k

---

## Interview Tips

- Clarify that only node pointers may be changed, not values.
- Explain how the dummy node avoids special‑case handling for the head.
- Mention that the algorithm runs in one pass with O(1) extra space.
- Discuss how to detect the end of a group safely.

## Follow-up Questions

- Can you implement the solution recursively?
- How would you modify the algorithm to handle a variable k for each group?
- What if the list is doubly linked—can you simplify the reversal?

## Key Takeaways

- **In‑place reversal** of a linked‑list segment using three pointers
- **Dummy node** technique to simplify head/tail connections
- **Group detection** by moving a pointer k steps ahead

## Related Problems

- Reverse Linked List
- Reverse Nodes in Even Length Groups
- Swap Nodes in Pairs
- Rotate List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
