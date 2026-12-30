# 61. Rotate List

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (fast/slow) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/rotate-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a linked list, rotate the list to the right by `k` places.

 

**Example 1:**

```
Input: head = [1,2,3,4,5], k = 2
Output: [4,5,1,2,3]
```

**Example 2:**

```
Input: head = [0,1,2], k = 4
Output: [2,0,1]
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[0, 500]`.

	- `-100 <= Node.val <= 100`

	- `0 <= k <= 2 * 10^9`

---

## Brute Force

Traverse the list k times, each time moving the last node to the front; this costs O(n·k) which is too slow for large k

## Intuition

The list length **n** determines the effective rotation because rotating by **n** yields the same list. By linking the tail to the head we form a circle and then break it at the correct position, which gives the rotated list in one pass.

## Optimal Approach

Use **two‑pointer** technique to find the new tail after **k % n** steps, then rewire pointers; the list is treated as a **circular linked list** temporarily.

## Step-by-Step Algorithm

1. Compute the length **n** of the list while locating the tail.
2. Set **k = k % n**; if **k == 0** return the original head.
3. Connect tail.next to head to form a circle.
4. Advance a pointer **new_tail** **n‑k‑1** steps from the head (or move **new_head** **k** steps).
5. Set **new_head = new_tail.next**, break the circle by setting **new_tail.next = None** and return **new_head**.

## Dry Run

- List: 1→2→3→4→5, k=2, n=5, k% n=2
- Connect tail (5) to head: 1→2→3→4→5→1 (circle)
- Move **new_tail** 5‑2‑1=2 steps from head: start at 1 →2 →3, so **new_tail**=3
- **new_head** = new_tail.next = 4
- Break circle: set 3.next = None → final list 4→5→1→2→3

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rotateRight(self, head: ListNode, k: int) -> ListNode:
        if not head or not head.next or k == 0:
            return head
        # 1) compute length and get tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        # 2) effective rotations
        k %= length
        if k == 0:
            return head
        # 3) make it circular
        tail.next = head
        # 4) find new tail: (length - k - 1) steps from head
        steps_to_new_tail = length - k - 1
        new_tail = head
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next
        # 5) break the circle
        new_head = new_tail.next
        new_tail.next = None
        return new_head
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | We traverse the list a constant number of times proportional to its length |
| **Space** | `O(1)` | Only a few pointer variables are used regardless of list size |

## Edge Cases

- Empty list (head is None)
- Single node list
- k is 0 or a multiple of n
- k larger than n

---

## Interview Tips

- Clarify that rotating by the length of the list results in the same list
- Mention handling of large k by using modulo
- Explain why forming a circular list simplifies pointer manipulation
- State the time and space complexities explicitly

## Follow-up Questions

- Can you rotate the list to the left?
- How would you rotate in-place if the list were doubly linked?
- What if you need to rotate multiple times with different k values efficiently?

## Key Takeaways

- **Modulo** reduces unnecessary rotations
- Turning the list into a **circular linked list** makes finding the split point trivial
- **Two‑pointer** traversal finds the new tail in a single pass

## Related Problems

- Reverse Linked List
- Linked List Cycle II
- Remove Nth Node From End of List
- Merge Two Sorted Lists

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
