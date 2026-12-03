class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        write = 0
        for read in range(len(nums)):
            # Keep first two elements or any element that differs from the element two spots before
            if write < 2 or nums[read] != nums[write - 2]:
                nums[write] = nums[read]
                write += 1
        return write
