# 160. Intersection of Two Linked Lists

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Two Pointers (Pointer Switching) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/intersection-of-two-linked-lists/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the heads of two singly linked-lists `headA` and `headB`, return the node at which the two lists intersect. If the two linked lists have no intersection at all, return `null`.

For example, the following two linked lists begin to intersect at node `c1`:

The test cases are generated such that there are no cycles anywhere in the entire linked structure.

**Note** that the linked lists must **retain their original structure** after the function returns.

**Custom Judge:**

The inputs to the **judge** are given as follows (your program is **not** given these inputs):

	- `intersectVal` - The value of the node where the intersection occurs. This is `0` if there is no intersected node.

	- `listA` - The first linked list.

	- `listB` - The second linked list.

	- `skipA` - The number of nodes to skip ahead in `listA` (starting from the head) to get to the intersected node.

	- `skipB` - The number of nodes to skip ahead in `listB` (starting from the head) to get to the intersected node.

The judge will then create the linked structure based on these inputs and pass the two heads, `headA` and `headB` to your program. If you correctly return the intersected node, then your solution will be **accepted**.

 

**Example 1:**

```
Input: intersectVal = 8, listA = [4,1,8,4,5], listB = [5,6,1,8,4,5], skipA = 2, skipB = 3
Output: Intersected at '8'
Explanation: The intersected node's value is 8 (note that this must not be 0 if the two lists intersect).
From the head of A, it reads as [4,1,8,4,5]. From the head of B, it reads as [5,6,1,8,4,5]. There are 2 nodes before the intersected node in A; There are 3 nodes before the intersected node in B.
- Note that the intersected node's value is not 1 because the nodes with value 1 in A and B (2nd node in A and 3rd node in B) are different node references. In other words, they point to two different locations in memory, while the nodes with value 8 in A and B (3rd node in A and 4th node in B) point to the same location in memory.
```

**Example 2:**

```
Input: intersectVal = 2, listA = [1,9,1,2,4], listB = [3,2,4], skipA = 3, skipB = 1
Output: Intersected at '2'
Explanation: The intersected node's value is 2 (note that this must not be 0 if the two lists intersect).
From the head of A, it reads as [1,9,1,2,4]. From the head of B, it reads as [3,2,4]. There are 3 nodes before the intersected node in A; There are 1 node before the intersected node in B.
```

**Example 3:**

```
Input: intersectVal = 0, listA = [2,6,4], listB = [1,5], skipA = 3, skipB = 2
Output: No intersection
Explanation: From the head of A, it reads as [2,6,4]. From the head of B, it reads as [1,5]. Since the two lists do not intersect, intersectVal must be 0, while skipA and skipB can be arbitrary values.
Explanation: The two lists do not intersect, so return null.
```

 

**Constraints:**

	- The number of nodes of `listA` is in the `m`.

	- The number of nodes of `listB` is in the `n`.

	- `1 <= m, n <= 3 * 10^4`

	- `1 <= Node.val <= 10^5`

	- `0 <= skipA <= m`

	- `0 <= skipB <= n`

	- `intersectVal` is `0` if `listA` and `listB` do not intersect.

	- `intersectVal == listA[skipA] == listB[skipB]` if `listA` and `listB` intersect.

 

**Follow up:** Could you write a solution that runs in `O(m + n)` time and use only `O(1)` memory?

---

## Brute Force

Traverse each list and compare every node of A with every node of B, which is O(m·n) time and O(1) space.

## Intuition

If we align the two pointers by traversing the longer list first, the remaining distance to the end becomes equal for both lists. **Switching heads** makes both pointers travel the same total length, so they meet at the intersection or at null.

## Optimal Approach

Use **two pointers** that start at the heads of the two lists and, when reaching the end, jump to the other list's head. This guarantees they sync after at most m+n steps.

## Step-by-Step Algorithm

1. Initialize pointer pA at headA and pB at headB.
2. While pA is not equal to pB, move pA to pA.next; if pA becomes null, set it to headB.
3. Move pB to pB.next; if pB becomes null, set it to headA.
4. When the loop exits, pA (or pB) is either the intersection node or null.

## Dry Run

- List A: 4→1→8→4→5, List B: 5→6→1→8→4→5; skipA=2, skipB=3
- pA starts at 4, pB at 5; they move step by step.
- After reaching the end of A, pA jumps to headB; after reaching end of B, pB jumps to headA.
- Both pointers now have walked 8 steps and meet at node with value 8, the intersection.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # Edge case: if either list is empty, no intersection
        if not headA or not headB:
            return None
        pA, pB = headA, headB
        # After at most 2 passes, pointers either meet at intersection or both become None
        while pA is not pB:
            pA = pA.next if pA else headB
            pB = pB.next if pB else headA
        return pA
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(m+n)` | Each pointer traverses at most the sum of both lengths once. |
| **Space** | `O(1)` | Only a few pointer variables are used regardless of list size. |

## Edge Cases

- Both heads are null
- One list is null
- No intersection (return null)
- Intersection at head
- Lists of different lengths

---

## Interview Tips

- Explain why the pointer‑switching guarantees meeting point without extra memory
- Mention that the algorithm preserves the original list structure
- State the time/space complexity clearly and why it is optimal
- If asked, discuss alternative hash‑set solution and its trade‑offs

## Follow-up Questions

- Can you modify the algorithm to return the index of intersection instead of the node?
- How would you handle lists that may contain cycles?
- What if the lists are doubly linked or you need to find the first common node in multiple lists?

## Key Takeaways

- **Two‑pointer switching** aligns traversals of unequal lengths
- **Intersection detection** can be done in O(1) extra space when lists are acyclic
- Understanding **pointer reset** is key for many linked‑list problems

## Related Problems

- Linked List Cycle II
- Remove Nth Node From End of List
- Merge Two Sorted Lists
- Detect Cycle in a Linked List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
