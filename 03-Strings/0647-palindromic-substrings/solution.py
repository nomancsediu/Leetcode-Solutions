class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0
        # helper to expand around a given left and right index
        def expand(l: int, r: int) -> None:
            nonlocal count
            while l >= 0 and r < n and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
        for i in range(n):
            # odd length palindromes, center at i
            expand(i, i)
            # even length palindromes, center between i and i+1
            expand(i, i + 1)
        return count
