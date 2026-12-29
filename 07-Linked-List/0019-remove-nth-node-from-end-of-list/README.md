# 19. Remove Nth Node From End of List

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (Fast & Slow) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a linked list, remove the `n^th` node from the end of the list and return its head.

 

**Example 1:**

```
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]
```

**Example 2:**

```
Input: head = [1], n = 1
Output: []
```

**Example 3:**

```
Input: head = [1,2], n = 1
Output: [1]
```

 

**Constraints:**

	- The number of nodes in the list is `sz`.

	- `1 <= sz <= 30`

	- `0 <= Node.val <= 100`

	- `1 <= n <= sz`

 

**Follow up:** Could you do this in one pass?

---

## Brute Force

Traverse the list to count its length, compute the position from the start, then traverse again to delete the node; O(2n) time, O(1) space

## Intuition

By advancing one pointer **n** steps ahead, the gap between the two pointers stays exactly **n** nodes. When the leading pointer hits the end, the trailing pointer is right before the node to remove, so we can delete it in one pass.

## Optimal Approach

Use the **two‑pointer** technique with a dummy head to handle edge cases uniformly. The fast pointer moves **n** steps first, then both fast and slow move together until fast reaches the list end.

## Step-by-Step Algorithm

1. Create a dummy node pointing to head to simplify removal of the first node.
2. Initialize two pointers, **fast** and **slow**, both at the dummy.
3. Move **fast** forward **n** steps.
4. Move both pointers forward together until **fast** reaches the last node (i.e., fast.next is None).
5. Now **slow.next** is the node to delete; adjust **slow.next** to skip it and return dummy.next.

## Dry Run

- List: 1→2→3→4→5, n=2. Dummy→1→2→3→4→5. fast moves 2 steps to node 2.
- Now fast at 2, slow at dummy. Advance both: fast→3, slow→1; fast→4, slow→2; fast→5, slow→3; fast→None, slow→3.
- slow.next is 4 (the 2nd from end). Skip it: slow.next = slow.next.next → 5.
- Result list: 1→2→3→5.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # Dummy node handles removal of the head uniformly
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy
        # Move fast n steps ahead
        for _ in range(n):
            fast = fast.next
        # Advance both until fast reaches the last node
        while fast.next:
            fast = fast.next
            slow = slow.next
        # Delete the nth node from end
        slow.next = slow.next.next
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited at most twice, but overall linear in the list length. |
| **Space** | `O(1)` | Only a few pointers are used regardless of list size. |

## Edge Cases

- Single‑node list (remove head)
- n equals list length (remove first real node)
- n equals 1 (remove last node)

---

## Interview Tips

- Mention the dummy node trick to avoid separate head‑removal logic.
- Explain why the gap of **n** guarantees the correct predecessor when fast reaches the end.
- State that the algorithm is single‑pass and uses constant extra space.

## Follow-up Questions

- Can you solve it without using a dummy node?
- What if the list is extremely long and you cannot store the whole list in memory?
- How would you adapt the solution for a doubly linked list?

## Key Takeaways

- **Two‑pointer** gap technique converts a “from the end” problem into a “from the start” one.
- A **dummy** node simplifies edge‑case handling for linked‑list modifications.

## Related Problems

- Remove Linked List Elements
- Reverse Linked List
- Linked List Cycle II

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
