class Solution:
    def nextGreaterElements(self, nums):
        n = len(nums)
        res = [-1] * n
        stack = []  # stores indices with decreasing values
        for i in range(2 * n):
            cur = i % n
            # Resolve elements that have a next greater element now
            while stack and nums[cur] > nums[stack[-1]]:
                idx = stack.pop()
                res[idx] = nums[cur]
            # Only push indices from the first traversal
            if i < n:
                stack.append(cur)
        return res
