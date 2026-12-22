class Solution:
    def firstBadVersion(self, n: int) -> int:
        """Binary search for the first bad version.
        The API isBadVersion(version) is provided by the platform.
        """
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                # mid could be the first bad, keep it in the range
                right = mid
            else:
                # first bad must be after mid
                left = mid + 1
        return left
