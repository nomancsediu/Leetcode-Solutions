class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # Edge case: empty s is always a subsequence
        if not s:
            return True
        i = 0  # pointer for s
        for ch in t:
            if i < len(s) and ch == s[i]:
                i += 1
                if i == len(s):
                    return True
        return i == len(s)
