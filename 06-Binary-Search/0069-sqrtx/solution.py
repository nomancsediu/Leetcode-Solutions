class Solution:
    def mySqrt(self, x: int) -> int:
        # Edge cases
        if x < 2:
            return x
        low, high = 1, x // 2
        ans = 0
        while low <= high:
            mid = (low + high) // 2
            # Use division to avoid overflow: mid*mid <= x  <=>  mid <= x//mid
            if mid <= x // mid:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans
