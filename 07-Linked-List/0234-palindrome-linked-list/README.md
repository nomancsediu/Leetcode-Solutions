# 234. Palindrome Linked List

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Two Pointers with In‑Place Reversal |
| **LeetCode** | [Open problem](https://leetcode.com/problems/palindrome-linked-list/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a singly linked list, return `true` if it is a palindrome or `false` otherwise.

 

**Example 1:**

```
Input: head = [1,2,2,1]
Output: true
```

**Example 2:**

```
Input: head = [1,2]
Output: false
```

 

**Constraints:**

	- The number of nodes in the list is in the range `[1, 10^5]`.

	- `0 <= Node.val <= 9`

 

**Follow up:** Could you do it in `O(n)` time and `O(1)` space?

---

## Brute Force

Copy the list values into an array and check if the array is a palindrome; O(n) time and O(n) space.

## Intuition

By **reversing the second half** of the list in place we can compare the first half and the reversed second half node‑by‑node. After the comparison we **restore** the original order to avoid side effects.

## Optimal Approach

Use **fast and slow pointers** to locate the middle, **reverse** the second half, compare the two halves, then **reverse again** to restore the list.

## Step-by-Step Algorithm

1. Initialize two pointers, **slow** and **fast**, at the head.
2. Move **fast** two steps and **slow** one step until **fast** reaches the end; **slow** will be at the middle.
3. Reverse the list starting from **slow** (the second half).
4. Iterate from the head and from the reversed half simultaneously, checking node values for equality.
5. After the check, reverse the second half again to restore the original list structure.

## Dry Run

- List: 1→2→2→1
- After moving pointers, slow points to the third node (value 2).
- Reverse from slow: second half becomes 1→2.
- Compare first half (1→2) with reversed half (1→2) → all match.
- Reverse second half again to get original list back.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
        if not head or not head.next:
            return True
        # Find middle (slow will point to start of second half)
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # Reverse second half
        prev = None
        curr = slow
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # prev is head of reversed second half
        first, second = head, prev
        result = True
        while second:
            if first.val != second.val:
                result = False
                break
            first = first.next
            second = second.next
        # Restore the list (reverse again)
        curr = prev
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # No need to reconnect because we reversed exactly the segment we altered
        return result
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each step (finding middle, reversing, comparing, restoring) traverses the list at most a constant number of times. |
| **Space** | `O(1)` | Only a few pointer variables are used; the list is modified in place. |

## Edge Cases

- Single node list – always a palindrome.
- Even vs. odd length lists – the middle node handling differs.
- All nodes have the same value.
- List with maximum length (10^5) to ensure O(1) extra space.

---

## Interview Tips

- State the brute‑force solution first to show understanding of the problem.
- Explain why O(1) space is required and how in‑place reversal satisfies it.
- Mention that you will restore the list to avoid side effects, which is important in real‑world code.
- Clarify handling of odd‑length lists (skip the middle node during comparison).

## Follow-up Questions

- Can you solve it without restoring the list?
- How would you adapt the solution for a doubly linked list?
- What if the node values were not limited to single digits?

## Key Takeaways

- **Fast‑slow pointers** locate the middle in one pass.
- **In‑place reversal** enables O(1) extra space.
- **Compare while traversing** both halves to avoid extra storage.

## Related Problems

- LeetCode 206. Reverse Linked List
- LeetCode 141. Linked List Cycle
- LeetCode 234. Palindrome Linked List (same problem)
- LeetCode 876. Middle of the Linked List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
