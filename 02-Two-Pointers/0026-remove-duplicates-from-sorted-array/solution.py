class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Edge case: empty list (though constraints guarantee at least 1 element)
        if not nums:
            return 0
        # slow points to the last unique element's index
        slow = 0
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow] = nums[fast]
        # Number of unique elements is slow+1
        return slow + 1
