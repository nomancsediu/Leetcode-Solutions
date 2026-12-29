# 142. Linked List Cycle II

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (Floyd’s Tortoise and Hare) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/linked-list-cycle-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `head` of a linked list, return the node where the cycle begins. If there is no cycle, return `null`.

There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the `next` pointer. Internally, `pos` is used to denote the index of the node that tail's `next` pointer is connected to (**0-indexed**). It is `-1` if there is no cycle. **Note that** `pos` **is not passed as a parameter**.

**Do not modify** the linked list.

 

**Example 1:**

```
Input: head = [3,2,0,-4], pos = 1
Output: tail connects to node index 1
Explanation: There is a cycle in the linked list, where tail connects to the second node.
```

**Example 2:**

```
Input: head = [1,2], pos = 0
Output: tail connects to node index 0
Explanation: There is a cycle in the linked list, where tail connects to the first node.
```

**Example 3:**

```
Input: head = [1], pos = -1
Output: no cycle
Explanation: There is no cycle in the linked list.
```

 

**Constraints:**

	- The number of the nodes in the list is in the range `[0, 10^4]`.

	- `-10^5 <= Node.val <= 10^5`

	- `pos` is `-1` or a **valid index** in the linked-list.

 

**Follow up:** Can you solve it using `O(1)` (i.e. constant) memory?

---

## Brute Force

Traverse the list storing each visited node in a hash set; when a node repeats you have found the cycle start. O(n) time, O(n) space

## Intuition

If a cycle exists, a fast pointer moving two steps and a slow pointer moving one step will eventually meet inside the loop. After meeting, resetting one pointer to the head and moving both one step at a time makes them meet again exactly at the cycle entry because the distance from head to entry equals the distance from meeting point to entry within the loop.

## Optimal Approach

Use **Floyd’s Tortoise‑and‑Hare** two‑pointer technique to detect a cycle and then locate its start, achieving O(1) extra space.

## Step-by-Step Algorithm

1. Initialize two pointers, **slow** and **fast**, both at **head**.
2. Move **slow** one step and **fast** two steps until they either meet (cycle detected) or **fast** reaches null (no cycle).
3. If a cycle is detected, move **slow** back to **head** while keeping **fast** at the meeting node.
4. Advance both **slow** and **fast** one step at a time; the node where they meet again is the **cycle start**.

## Dry Run

- List: 3→2→0→-4→(back to 2). Start: slow=fast=3.
- Iter1: slow=2, fast=0; no meet.
- Iter2: slow=0, fast=2; no meet.
- Iter3: slow=-4, fast=-4 → meet inside loop.
- Reset slow to head (3).
- Step both: slow=2, fast=2 → meet at node with value 2, the cycle entry.

---

## Code

```python
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: ListNode) -> ListNode:
        # Phase 1: detect if a cycle exists
        slow = fast = head
        while fast and fast.next:
            slow = slow.next          # move 1 step
            fast = fast.next.next     # move 2 steps
            if slow is fast:
                # Cycle detected; break to find entry
                break
        else:
            # No cycle
            return None
        # Phase 2: find the entry point of the cycle
        slow = head
        while slow is not fast:
            slow = slow.next
            fast = fast.next
        return slow
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each pointer traverses at most a constant number of passes over the list. |
| **Space** | `O(1)` | Only a few pointer variables are used regardless of list size. |

## Edge Cases

- Empty list (head is null)
- Single node without a cycle
- Single node with a self‑loop
- No cycle in a longer list

---

## Interview Tips

- State the brute‑force hash‑set solution first to show baseline understanding.
- Explain why Floyd’s algorithm works by comparing distances traveled by the two pointers.
- Mention that resetting one pointer to head aligns the remaining distances to the entry point.
- Clarify that the algorithm does not modify the list and uses constant extra memory.

## Follow-up Questions

- How would you modify the algorithm to return the length of the cycle?
- Can you detect a cycle in a linked list that may contain multiple cycles (e.g., a graph structure)?
- What if the list nodes are immutable and you cannot add extra fields?

## Key Takeaways

- **Floyd’s Tortoise‑and‑Hare** detects cycles in O(1) space.
- After detection, moving one pointer to **head** and advancing both equally finds the **cycle entry**.
- Two‑pointer techniques often turn O(n) space problems into O(1) space solutions.

## Related Problems

- Linked List Cycle
- Remove Linked List Elements
- Reverse Linked List
- Intersection of Two Linked Lists

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
