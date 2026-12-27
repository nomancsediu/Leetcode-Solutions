# 203. Remove Linked List Elements

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Dummy head (sentinel) traversal |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-linked-list-elements/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a linked list and an integer `val`, remove all the nodes of the linked list that has `Node.val == val`, and return the new head.

 

**Example 1:**

```
Input: head = [1,2,6,3,4,5,6], val = 6
Output: [1,2,3,4,5]
```

**Example 2:**

```
Input: head = [], val = 1
Output: []
```

**Example 3:**

```
Input: head = [7,7,7,7], val = 7
Output: []
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[0, 10^4]`.

	- `1 <= Node.val <= 50`

	- `0 <= val <= 50`

---

## Brute Force

Iterate through the list, for each node check if its value equals val and remove by adjusting previous node's next pointer; O(n) time but handling head deletions is cumbersome.

## Intuition

By inserting a **dummy sentinel node** before the real head we can treat every node uniformly, eliminating special‑case logic for removing the original head.

## Optimal Approach

Use a **single pass** with a **dummy head** and a pointer that always trails the current node, relinking when a node's value matches the target.

## Step-by-Step Algorithm

1. Create a dummy node whose next points to the original head.
2. Initialize a pointer `prev` to the dummy.
3. Traverse the list with `curr = prev.next` while `curr` is not null.
4. If `curr.val == val`, set `prev.next = curr.next` to skip the node; otherwise move `prev` forward.
5. Advance `curr` to the next node each iteration.
6. Return `dummy.next` as the new head.

## Dry Run

- List: 1→2→6→3, val=6, dummy→1→2→6→3
- prev=dummy, curr=1 (1≠6) → move prev to 1
- curr=2 (2≠6) → move prev to 2
- curr=6 (6==6) → prev.next = 3, list becomes dummy→1→2→3
- curr=3 (3≠6) → move prev to 3, end.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        # Dummy node to handle deletions at the head uniformly
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        curr = head
        while curr:
            if curr.val == val:
                # Skip the current node
                prev.next = curr.next
            else:
                # Move prev only when we keep the node
                prev = curr
            curr = curr.next
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited exactly once. |
| **Space** | `O(1)` | Only a few pointers are used regardless of list size. |

## Edge Cases

- Empty list
- All nodes have the target value
- Target value appears at the head or tail
- Single‑node list

---

## Interview Tips

- Mention the dummy node early to avoid head‑removal edge cases.
- Clarify that the list is singly linked and you cannot go backwards.
- State the time and space complexities before coding.
- Discuss how you would test with empty and full‑removal cases.

## Follow-up Questions

- How would you solve it recursively?
- Can you remove nodes in-place without a dummy node?
- What if the list were doubly linked?

## Key Takeaways

- **Dummy/sentinel node** simplifies linked‑list edge handling.
- **Single‑pass** traversal is sufficient for removal problems.
- Maintaining a **prev pointer** lets you relink without extra memory.

## Related Problems

- 203. Remove Linked List Elements
- 237. Delete Node in a Linked List
- 328. Odd Even Linked List
- 92. Reverse Linked List II

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
