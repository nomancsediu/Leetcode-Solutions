class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Edge case: k == 0 means no two distinct indices can satisfy the condition
        if k == 0:
            return False
        window = set()
        for i, num in enumerate(nums):
            if num in window:
                return True
            window.add(num)
            # Keep the window size at most k
            if len(window) > k:
                # Remove the element that is now out of the k-range
                window.remove(nums[i - k])
        return False
