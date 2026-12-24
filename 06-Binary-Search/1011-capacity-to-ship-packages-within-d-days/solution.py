class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        # lower bound is the heaviest single package
        low = max(weights)
        # upper bound is shipping everything in one day
        high = sum(weights)
        # binary search for minimal feasible capacity
        while low < high:
            mid = (low + high) // 2
            # check if we can ship with capacity mid
            needed = 1  # at least one day
            cur = 0
            for w in weights:
                if cur + w > mid:
                    needed += 1
                    cur = 0
                cur += w
            if needed <= days:
                high = mid
            else:
                low = mid + 1
        return low
