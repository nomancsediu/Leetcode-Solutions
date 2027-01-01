class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """Return the maximum depth of a binary tree using recursive DFS."""
        if not root:
            return 0
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)
        return 1 + max(left_depth, right_depth)
