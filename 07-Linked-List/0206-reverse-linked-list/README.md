# 206. Reverse Linked List

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Iterative/Recursive Reversal |
| **LeetCode** | [Open problem](https://leetcode.com/problems/reverse-linked-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a singly linked list, reverse the list, and return the reversed list.

 

**Example 1:**

```
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]
```

**Example 2:**

```
Input: head = [1,2]
Output: [2,1]
```

**Example 3:**

```
Input: head = []
Output: []
```

 

**Constraints:**

	- The number of nodes in the list is the range `[0, 5000]`.

	- `-5000 <= Node.val <= 5000`

 

**Follow up:** A linked list can be reversed either iteratively or recursively. Could you implement both?

---

## Brute Force

Create a new list and prepend each node's value, which uses O(n) extra space.

## Intuition

By **relinking** each node's next pointer to its predecessor we can walk the list once and build the reversed order in‑place, achieving O(1) extra memory.

## Optimal Approach

Use **two‑pointer** iteration (prev and curr) to reverse links, and optionally a **recursive** helper that returns the new head.

## Step-by-Step Algorithm

1. **Initialize** prev = None and curr = head.
2. **Iterate** while curr is not None: store next = curr.next, set curr.next = prev, move prev = curr and curr = next.
3. **Return** prev as the new head after the loop ends.
4. For recursion: define a helper that returns (new_head, tail) or simply reverse by returning head of reversed sublist and linking current node after it.

## Dry Run

- List: 1→2→3→None, prev=None, curr=1
- Store next=2, set 1.next=None, prev=1, curr=2
- Store next=3, set 2.next=1, prev=2, curr=3
- Store next=None, set 3.next=2, prev=3, curr=None
- Loop ends, return prev (3) → 3→2→1→None

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        """Iterative in‑place reversal of a singly linked list."""
        prev = None
        curr = head
        while curr:
            nxt = curr.next      # store next node
            curr.next = prev     # reverse link
            prev = curr          # move prev forward
            curr = nxt           # move curr forward
        return prev

    def reverseListRecursive(self, head: ListNode) -> ListNode:
        """Recursive reversal returning new head."""
        if not head or not head.next:
            return head
        new_head = self.reverseListRecursive(head.next)
        head.next.next = head  # make next node point back to current
        head.next = None       # break original link
        return new_head
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited exactly once. |
| **Space** | `O(1)` | Only a few pointer variables are used regardless of list size. |

## Edge Cases

- Empty list (head is None)
- Single node list
- Very long list (check recursion depth if using recursive version)

---

## Interview Tips

- Clarify whether in‑place reversal is required.
- Mention both iterative and recursive solutions and discuss their trade‑offs.
- Explain how you handle the head pointer update.

## Follow-up Questions

- How would you reverse a sublist between positions m and n?
- Can you reverse the list in groups of k nodes?
- What if the list is doubly linked?

## Key Takeaways

- **Two‑pointer** technique is useful for in‑place list transformations.
- Reversing links is a classic **pointer manipulation** pattern.
- Recursive reversal showcases **call stack** as implicit storage.

## Related Problems

- Reverse Linked List II
- Reverse Nodes in k-Group
- Swap Nodes in Pairs
- Add Two Numbers

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
