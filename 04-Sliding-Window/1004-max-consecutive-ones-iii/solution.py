class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zero_count = 0
        max_len = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            # shrink window until zero_count <= k
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            # update answer
            max_len = max(max_len, right - left + 1)
        return max_len
