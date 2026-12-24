class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            # If mid element is less than its right neighbor, peak must be right side
            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid
        return low
