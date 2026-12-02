class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            cur = numbers[left] + numbers[right]
            if cur == target:
                # convert to 1‑indexed result
                return [left + 1, right + 1]
            elif cur < target:
                left += 1  # need a larger sum
            else:
                right -= 1  # need a smaller sum
        # The problem guarantees exactly one solution, so we never reach here
        return []
