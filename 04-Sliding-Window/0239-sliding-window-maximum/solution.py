class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        dq = deque()  # stores indices, values are decreasing
        res = []
        for i, num in enumerate(nums):
            # Remove indices that are out of the current window
            if dq and dq[0] <= i - k:
                dq.popleft()
            # Maintain decreasing order: discard smaller values
            while dq and nums[dq[-1]] < num:
                dq.pop()
            dq.append(i)
            # Window is ready, record the max (front of deque)
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res
