class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        # Map from prefix sum to earliest index where it occurs
        prefix_index = {0: -1}
        max_len = 0
        cur_sum = 0
        for i, num in enumerate(nums):
            # Treat 0 as -1, 1 as +1
            cur_sum += -1 if num == 0 else 1
            if cur_sum in prefix_index:
                # Length of subarray with equal 0s and 1s
                max_len = max(max_len, i - prefix_index[cur_sum])
            else:
                # Store first occurrence of this sum
                prefix_index[cur_sum] = i
        return max_len
