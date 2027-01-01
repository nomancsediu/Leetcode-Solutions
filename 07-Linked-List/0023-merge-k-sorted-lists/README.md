# 23. Merge k Sorted Lists

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Linked List |
| **Pattern** | Heap (Priority Queue) Merge |
| **LeetCode** | [Open problem](https://leetcode.com/problems/merge-k-sorted-lists/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an array of `k` linked-lists `lists`, each linked-list is sorted in ascending order.

Merge all the linked-lists into one sorted linked-list and return it.

 

**Example 1:**

```
Input: lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]
Explanation: The linked-lists are:
[
  1->4->5,
  1->3->4,
  2->6
]
merging them into one sorted linked list:
1->1->2->3->4->4->5->6
```

**Example 2:**

```
Input: lists = []
Output: []
```

**Example 3:**

```
Input: lists = [[]]
Output: []
```

 

**Constraints:**

	- `k == lists.length`

	- `0 <= k <= 10^4`

	- `0 <= lists[i].length <= 500`

	- `-10^4 <= lists[i][j] <= 10^4`

	- `lists[i]` is sorted in **ascending order**.

	- The sum of `lists[i].length` will not exceed `10^4`.

---

## Brute Force

Collect all node values, sort them, and rebuild the list; O(N log N) time and O(N) extra space.

## Intuition

All lists are already sorted, so the smallest head among them is always the next element of the merged list. By repeatedly extracting the minimum head we can build the result in linear time using a **min‑heap**.

## Optimal Approach

Use a **min‑heap** to keep the current smallest node from each non‑empty list; pop the smallest, attach it to the result, and push its next node back into the heap.

## Step-by-Step Algorithm

1. Initialize an empty **min‑heap**.
2. Push the head of each non‑empty list onto the heap as a tuple (node.val, index, node) to break ties.
3. Create a dummy head for the result list and a pointer `cur`.
4. While the heap is not empty, pop the smallest node, attach it to `cur.next`, move `cur`, and if the popped node has a next, push that next node onto the heap.
5. Return `dummy.next` as the merged list.

## Dry Run

- Input lists: [1->4->5, 1->3->4, 2->6]
- Heap after initial push: [(1,0,1), (1,1,1), (2,2,2)]
- Pop (1,0) -> result: 1, push 4 from list0; heap: [(1,1), (2,2), (4,0)]
- Pop (1,1) -> result: 1->1, push 3 from list1; heap: [(2,2), (4,0), (3,1)]
- Pop (2,2) -> result: 1->1->2, push 6; heap: [(3,1), (4,0), (6,2)]
- Continue similarly until heap empty, final list: 1->1->2->3->4->4->5->6.

---

## Code

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

import heapq

class Solution:
    def mergeKLists(self, lists):
        """Merge k sorted linked lists and return the head of the merged list."""
        # Min‑heap will store tuples of (node value, list index, node reference)
        heap = []
        for i, node in enumerate(lists):
            if node:  # only non‑empty lists
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode(0)
        cur = dummy
        while heap:
            val, idx, node = heapq.heappop(heap)
            cur.next = node
            cur = cur.next
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))
        return dummy.next
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(N log k)` | Each of the N nodes is pushed and popped from a heap of size at most k. |
| **Space** | `O(k)` | The heap stores at most one node from each of the k lists. |

## Edge Cases

- Empty `lists` array.
- All inner lists are empty.
- Only one non‑empty list.
- Lists contain duplicate values.

---

## Interview Tips

- Mention that a simple list‑concatenate‑sort solution works but uses extra memory and is slower.
- Explain why a heap gives O(N log k) versus O(N log N) when k << N.
- Clarify tie‑breaking in the heap (use index) to avoid comparison of ListNode objects.
- Discuss alternative divide‑and‑conquer merging for O(N log k) without a heap.

## Follow-up Questions

- How would you merge the lists without extra space (in‑place)?
- Can you implement the divide‑and‑conquer approach and compare its constants?
- What if the lists are stored in a stream and you cannot load all heads at once?

## Key Takeaways

- **Min‑heap** is ideal for merging multiple sorted streams.
- Always push a tuple (value, source_id, node) to avoid Python's object comparison errors.
- When k is large, O(N log k) is much better than O(N log N).

## Related Problems

- Merge Two Sorted Lists
- Sort List
- Kth Smallest Element in a Sorted Matrix
- Find Median from Data Stream

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
