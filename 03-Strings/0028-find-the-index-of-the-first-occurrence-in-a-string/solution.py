class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Edge case: empty needle (LeetCode defines return 0)
        if not needle:
            return 0
        n, m = len(haystack), len(needle)
        if m > n:
            return -1
        # Build LPS array for needle
        lps = [0] * m
        length = 0  # length of the previous longest prefix suffix
        i = 1
        while i < m:
            if needle[i] == needle[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        # Search using KMP
        i = j = 0
        while i < n:
            if haystack[i] == needle[j]:
                i += 1
                j += 1
                if j == m:
                    return i - j  # match found
            else:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        return -1
