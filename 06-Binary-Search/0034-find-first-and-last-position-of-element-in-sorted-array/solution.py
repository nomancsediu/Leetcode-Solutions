class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def find_left() -> int:
            low, high = 0, len(nums) - 1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
            # low is the first index >= target
            return low
        def find_right() -> int:
            low, high = 0, len(nums) - 1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] <= target:
                    low = mid + 1
                else:
                    high = mid - 1
            # high is the last index <= target
            return high
        left = find_left()
        right = find_right()
        # verify target exists within bounds
        if left <= right and left < len(nums) and nums[left] == target and nums[right] == target:
            return [left, right]
        return [-1, -1]
