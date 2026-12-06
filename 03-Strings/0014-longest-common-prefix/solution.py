class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # Edge case: if list is empty (not possible per constraints) return empty string
        if not strs:
            return ""
        # Start with the first string as the tentative prefix
        prefix = strs[0]
        # Iterate over the remaining strings
        for s in strs[1:]:
            # Find the common length between prefix and current string
            i = 0
            # Compare characters until mismatch or end of one string
            while i < len(prefix) and i < len(s) and prefix[i] == s[i]:
                i += 1
            # Trim the prefix to the common part
            prefix = prefix[:i]
            # If at any point the prefix is empty, no common prefix exists
            if not prefix:
                return ""
        return prefix
