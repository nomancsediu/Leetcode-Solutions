class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        # start with a feasible sum
        best_sum = nums[0] + nums[1] + nums[2]
        for i in range(n - 2):
            left, right = i + 1, n - 1
            while left < right:
                cur = nums[i] + nums[left] + nums[right]
                # update best if closer to target
                if abs(cur - target) < abs(best_sum - target):
                    best_sum = cur
                if cur == target:
                    return target  # exact match
                elif cur < target:
                    left += 1  # need a larger sum
                else:
                    right -= 1  # need a smaller sum
        return best_sum
