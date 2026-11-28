class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        while i < n:
            cur = nums[i]
            # Check if cur is in the correct range and not already in the right place
            if 1 <= cur <= n and nums[cur - 1] != cur:
                # Swap cur to its correct position at index cur-1
                nums[i], nums[cur - 1] = nums[cur - 1], nums[i]
                # Do not increment i, need to re-evaluate the new nums[i]
            else:
                i += 1
        # After placement, the first index where value is wrong gives the answer
        for idx in range(n):
            if nums[idx] != idx + 1:
                return idx + 1
        return n + 1
