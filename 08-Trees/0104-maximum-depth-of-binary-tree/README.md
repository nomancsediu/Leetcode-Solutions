# 104. Maximum Depth of Binary Tree

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Trees |
| **Pattern** | Depth-First Search (DFS) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/maximum-depth-of-binary-tree/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given the `root` of a binary tree, return its maximum depth.

A binary tree's **maximum depth** is the number of nodes along the longest path from the root node down to the farthest leaf node.

 

**Example 1:**

```
Input: root = [3,9,20,null,null,15,7]
Output: 3
```

**Example 2:**

```
Input: root = [1,null,2]
Output: 2
```

 

**Constraints:**

	- The number of nodes in the tree is in the range `[0, 10^4]`.

	- `-100 <= Node.val <= 100`

---

## Brute Force

Recursively compute depth of left and right subtrees for each node, returning max+1; O(n) time, O(n) space due to recursion stack in worst case

## Intuition

The **maximum depth** is simply the longest root‑to‑leaf path. By exploring each branch fully (**DFS**) we can compare the depths of left and right subtrees and keep the larger one, adding one for the current node.

## Optimal Approach

Use **recursive DFS** (or an explicit stack) to traverse the tree, returning the depth of each subtree and combining them with a max operation.

## Step-by-Step Algorithm

1. If the current node is null, return 0 (base case).
2. Recursively call the function on the left child to get leftDepth.
3. Recursively call the function on the right child to get rightDepth.
4. Return **1 + max(leftDepth, rightDepth)** as the depth for the current node.

## Dry Run

- Start at root (3). leftDepth = dfs(9) -> leftDepth=0,rightDepth=0 => returns 1; rightDepth = dfs(20) -> leftDepth=dfs(15)=1, rightDepth=dfs(7)=1 => returns 2; root returns 1+max(1,2)=3

---

## Code

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """Return the maximum depth of a binary tree using recursive DFS."""
        if not root:
            return 0
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)
        return 1 + max(left_depth, right_depth)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each node is visited exactly once. |
| **Space** | `O(h)` | Recursion stack depth equals tree height h, worst‑case O(n) for a skewed tree. |

## Edge Cases

- Empty tree (root is None) should return 0
- Tree with only one node returns 1
- Highly unbalanced tree (skewed)
- Tree where all nodes are on one side

---

## Interview Tips

- Clarify definition of depth (nodes count, not edges)
- Mention both recursive and iterative stack solutions
- Discuss time/space trade‑offs and worst‑case recursion depth
- Consider tail‑recursion or converting to BFS if stack overflow is a concern

## Follow-up Questions

- Can you implement it iteratively using a queue (BFS)?
- How would you modify the solution to return the minimum depth?
- What if the tree is extremely deep – how to avoid recursion limit issues?

## Key Takeaways

- **DFS** naturally yields depth information by aggregating results from subtrees
- **Base case** of null node returns 0 simplifies recursion
- Maximum depth = **1 + max(leftDepth, rightDepth)**

## Related Problems

- Binary Tree Minimum Depth
- Balanced Binary Tree
- Diameter of Binary Tree
- Path Sum

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
