class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            # If mid element is greater than the rightmost element,
            # the minimum must be to the right of mid.
            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                # Otherwise the minimum is at mid or to the left.
                high = mid
        return nums[low]
