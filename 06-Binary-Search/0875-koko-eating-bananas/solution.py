class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Helper to compute required hours for a given speed k
        def hours_needed(k: int) -> int:
            total = 0
            for p in piles:
                # ceiling division without float
                total += (p + k - 1) // k
            return total

        low, high = 1, max(piles)
        while low < high:
            mid = (low + high) // 2
            if hours_needed(mid) <= h:
                high = mid  # mid works, try smaller
            else:
                low = mid + 1  # mid too slow
        return low
