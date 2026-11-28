class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Initialize the max, min product ending at the first element
        max_prod = min_prod = ans = nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            # If n is negative, max and min swap roles
            if n < 0:
                max_prod, min_prod = min_prod, max_prod
            # Compute new max and min products ending at i
            max_prod = max(n, max_prod * n)
            min_prod = min(n, min_prod * n)
            # Update global answer
            ans = max(ans, max_prod)
        return ans
