# 2. Add Two Numbers

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Iterative traversal with carry |
| **LeetCode** | [Open problem](https://leetcode.com/problems/add-two-numbers/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given two **non-empty** linked lists representing two non-negative integers. The digits are stored in **reverse order**, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself.

 

**Example 1:**

```
Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.
```

**Example 2:**

```
Input: l1 = [0], l2 = [0]
Output: [0]
```

**Example 3:**

```
Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
Output: [8,9,9,9,0,0,0,1]
```

 

**Constraints:**

	- The number of nodes in each linked list is in the range `[1, 100]`.

	- `0 <= Node.val <= 9`

	- It is guaranteed that the list represents a number that does not have leading zeros.

---

## Brute Force

Convert each linked list to an integer, add them, then build a new list from the sum; this uses O(n) extra space for the integer conversion and may overflow for large numbers

## Intuition

Because the digits are stored in reverse order, we can **process both lists simultaneously from the least significant digit**, maintaining a **carry** just like elementary addition. This lets us build the result list on the fly without extra conversion.

## Optimal Approach

We use **iterative traversal** of both linked lists while keeping a **carry** variable. A dummy head simplifies list construction.

## Step-by-Step Algorithm

1. Initialize a dummy head node and a pointer `curr` to it; set `carry = 0`.
2. While either `l1` or `l2` or `carry` is non‑null: compute `val1` and `val2` from the current nodes (or 0 if a list is exhausted).
3. Calculate `total = val1 + val2 + carry`, set `carry = total // 10` and create a new node with `total % 10` attached to `curr`.
4. Advance `curr` and the input pointers (`l1`, `l2`) if they are not null.

## Dry Run

- l1=[2,4,3], l2=[5,6,4]; start carry=0
- Iter1: 2+5+0=7 → node 7, carry=0
- Iter2: 4+6+0=10 → node 0, carry=1
- Iter3: 3+4+1=8 → node 8, carry=0
- Both lists end, carry=0 → stop; result [7,0,8]

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode(0)
        curr = dummy
        carry = 0
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total = v1 + v2 + carry
            carry = total // 10
            curr.next = ListNode(total % 10)
            curr = curr.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited once, where n is the length of the longer list |
| **Space** | `O(1)` | Only a few pointers and an integer carry are used besides the output list |

## Edge Cases

- Both lists consist of a single 0 node
- One list is longer than the other
- Final carry creates an extra node (e.g., [9]+[1])

---

## Interview Tips

- Clarify that the lists are in reverse order, so you add from head to tail
- Mention using a dummy head to avoid handling the head separately
- Explain how you handle different lengths and the final carry
- State the time and space complexities explicitly

## Follow-up Questions

- Can you solve it recursively?
- How would you modify the solution if the digits were stored in forward order?
- What if the input size could be up to 10^5 nodes – does your solution still meet constraints?

## Key Takeaways

- **Carry propagation** is a common technique when adding digit‑wise representations
- **Dummy head** simplifies linked‑list construction
- Processing two lists **in parallel** works for many merge‑style problems

## Related Problems

- Add Two Numbers II
- Merge Two Sorted Lists
- Reverse Linked List
- Linked List Cycle

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
