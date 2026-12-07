class Solution:
    def romanToInt(self, s: str) -> int:
        # Mapping of single Roman symbols to their integer values
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        n = len(s)
        for i in range(n - 1):
            cur = values[s[i]]
            nxt = values[s[i + 1]]
            # If current value is less than next, it must be subtracted
            if cur < nxt:
                total -= cur
            else:
                total += cur
        # Add the value of the last character
        total += values[s[-1]]
        return total
