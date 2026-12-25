# 21. Merge Two Sorted Lists

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Linked List |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/merge-two-sorted-lists/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given the heads of two sorted linked lists `list1` and `list2`.

Merge the two lists into one **sorted** list. The merged list must contain all the original nodes, with their links rearranged so that the values are in non-decreasing order.

Return the head of the merged linked list.

 

**Example 1:**

```
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
```

**Example 2:**

```
Input: list1 = [], list2 = []
Output: []
```

**Example 3:**

```
Input: list1 = [], list2 = [0]
Output: [0]
```

 

**Constraints:**

	- The number of nodes in both lists is in the range `[0, 50]`.

	- `-100 <= Node.val <= 100`

	- Both `list1` and `list2` are sorted in **non-decreasing** order.

---

## Brute Force

Iterate through both lists and for each node append a new node with the smaller value to a new list, creating O(n) extra nodes and O(n) time.

## Intuition

By **reusing the existing nodes** we can stitch them together in sorted order without extra allocation. A **dummy head** lets us build the merged list easily while advancing pointers in both input lists.

## Optimal Approach

Use the **two‑pointer** technique with a dummy sentinel node to merge the lists in place.

## Step-by-Step Algorithm

1. Initialize a dummy node and a tail pointer pointing to it.
2. While both list1 and list2 are non‑null, compare their values.
3. Append the smaller node to tail, move the chosen list pointer forward, and advance tail.
4. After the loop, link tail to the remaining non‑empty list (if any).
5. Return dummy.next as the head of the merged list.

## Dry Run

- list1:1→2→4, list2:1→3→4; dummy->None, tail=dummy
- Compare 1 and 1, pick list1 node 1, tail->1, move list1 to 2
- Compare 2 and 1, pick list2 node 1, tail->1, move list2 to 3
- Compare 2 and 3, pick list1 node 2, tail->2, move list1 to 4
- Compare 4 and 3, pick list2 node 3, tail->3, move list2 to 4
- Compare 4 and 4, pick list1 node 4, tail->4, move list1 to None
- list1 is None, attach remaining list2 node 4, final list:1→1→2→3→4→4

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        dummy = ListNode()  # sentinel node
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        # attach the remaining part
        tail.next = list1 if list1 else list2
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited exactly once. |
| **Space** | `O(1)` | We only use a few pointers regardless of input size. |

## Edge Cases

- Both lists empty
- One list empty
- All nodes of one list smaller than the other
- Lists contain duplicate values

---

## Interview Tips

- Clarify that you will reuse nodes rather than allocate new ones.
- Mention the dummy head simplifies edge‑case handling.
- State the time and space complexities explicitly.
- If asked, discuss how to handle very long lists or recursion vs iteration.

## Follow-up Questions

- Can you implement the merge recursively?
- How would you merge k sorted lists efficiently?
- What changes if the lists are doubly linked?

## Key Takeaways

- **Two‑pointer** merging works for any two sorted sequences.
- A **dummy sentinel** node removes the need for special‑case head handling.
- In‑place linking gives **O(1)** auxiliary space.

## Related Problems

- Merge k Sorted Lists
- Intersection of Two Linked Lists
- Remove Nth Node From End of List
- Reverse Linked List

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
