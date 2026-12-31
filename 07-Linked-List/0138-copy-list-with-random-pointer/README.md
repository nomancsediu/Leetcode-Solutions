# 138. Copy List with Random Pointer

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Linked List |
| **Pattern** | Hash Map lookup |
| **LeetCode** | [Open problem](https://leetcode.com/problems/copy-list-with-random-pointer/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

A linked list of length `n` is given such that each node contains an additional random pointer, which could point to any node in the list, or `null`.

Construct a **deep copy** of the list. The deep copy should consist of exactly `n` **brand new** nodes, where each new node has its value set to the value of its corresponding original node. Both the `next` and `random` pointer of the new nodes should point to new nodes in the copied list such that the pointers in the original list and copied list represent the same list state. **None of the pointers in the new list should point to nodes in the original list**.

For example, if there are two nodes `X` and `Y` in the original list, where `X.random --> Y`, then for the corresponding two nodes `x` and `y` in the copied list, `x.random --> y`.

Return the head of the copied linked list.

The linked list is represented in the input/output as a list of `n` nodes. Each node is represented as a pair of `[val, random_index]` where:

	- `val`: an integer representing `Node.val`

	- `random_index`: the index of the node (range from `0` to `n-1`) that the `random` pointer points to, or `null` if it does not point to any node.

Your code will **only** be given the `head` of the original linked list.

 

**Example 1:**

```
Input: head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
Output: [[7,null],[13,0],[11,4],[10,2],[1,0]]
```

**Example 2:**

```
Input: head = [[1,1],[2,1]]
Output: [[1,1],[2,1]]
```

**Example 3:**

****

```
Input: head = [[3,null],[3,0],[3,null]]
Output: [[3,null],[3,0],[3,null]]
```

 

**Constraints:**

	- `0 <= n <= 1000`

	- `-10^4 <= Node.val <= 10^4`

	- `Node.random` is `null` or is pointing to some node in the linked list.

---

## Brute Force

Create new nodes for each original node and then for each node, search the original list to find the target of its random pointer, leading to O(n^2) time.

## Intuition

By storing a mapping from original nodes to their clones, we can retrieve any cloned counterpart in O(1) time. This lets us set both **next** and **random** pointers without repeated scans, achieving linear time.

## Optimal Approach

Use a **hash map** (dictionary) to map each original node to its newly created copy, then link the copies using the stored relationships.

## Step-by-Step Algorithm

1. Iterate through the original list and create a copy node for each original node; store the pair in a dictionary `orig -> copy`.
2. Traverse the original list again; for each original node set `copy.next = dict[original.next]` (or None).
3. Similarly set `copy.random = dict[original.random]` (or None).
4. Return the copy of the original head (`dict[head]`).

## Dry Run

- Original list: A(val=7) -> B(val=13) -> C(val=11) with randoms: A.null, B->A, C->B.
- First pass creates copies a,b,c and map {A:a, B:b, C:c}.
- Second pass sets a.next=b, a.random=None; b.next=c, b.random=a; c.next=None, c.random=b.
- Return a as new head, which mirrors the original structure.

---

## Code

```python
class Node:
    def __init__(self, val: int, next: 'Node'=None, random: 'Node'=None):
        self.val = val
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Node') -> 'Node':
        if not head:
            return None
        # First pass: copy each node and store mapping
        old_to_new = {}
        cur = head
        while cur:
            old_to_new[cur] = Node(cur.val)
            cur = cur.next
        # Second pass: assign next and random pointers
        cur = head
        while cur:
            copy_node = old_to_new[cur]
            copy_node.next = old_to_new.get(cur.next)
            copy_node.random = old_to_new.get(cur.random)
            cur = cur.next
        return old_to_new[head]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited a constant number of times. |
| **Space** | `O(n)` | The hash map stores one entry per original node. |

## Edge Cases

- Empty list (head is None)
- Single node where random points to itself
- Random pointers forming cycles
- All random pointers are null

---

## Interview Tips

- Clarify that the output must be a deep copy with no shared nodes.
- Mention the O(n^2) naive approach first, then propose the hash‑map optimization.
- Explain why a hash map gives O(1) look‑ups for both next and random links.
- If asked, discuss the O(1) space variant that interleaves copied nodes between originals.

## Follow-up Questions

- Can you solve it with O(1) extra space?
- How would you modify the solution if the list were doubly linked?
- What if the nodes also had a 'child' pointer forming a multilevel list?

## Key Takeaways

- **Hash map** is a go‑to for cloning structures with arbitrary pointers.
- Separate **node creation** and **pointer assignment** phases simplify reasoning.
- Understanding **deep copy** vs shallow copy is essential for linked structures.

## Related Problems

- Copy List with Random Pointer (O(1) Space)
- Clone Graph
- Reverse Linked List
- Merge Two Sorted Lists

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
