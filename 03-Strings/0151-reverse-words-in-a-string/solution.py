class Solution:
    def reverseWords(self, s: str) -> str:
        # Convert to mutable list of characters
        chars = list(s)
        n = len(chars)
        # Helper to reverse a sub‑list in place
        def reverse(l, r):
            while l < r:
                chars[l], chars[r] = chars[r], chars[l]
                l += 1
                r -= 1
        # 1. Reverse the whole string
        reverse(0, n - 1)
        # 2. Reverse each word
        i = 0
        while i < n:
            # skip spaces
            if chars[i] == ' ':
                i += 1
                continue
            start = i
            while i < n and chars[i] != ' ':
                i += 1
            end = i - 1
            reverse(start, end)
        # 3. Build result while collapsing multiple spaces
        result = []
        i = 0
        while i < n:
            # skip leading spaces
            while i < n and chars[i] == ' ':
                i += 1
            if i >= n:
                break
            # collect a word
            while i < n and chars[i] != ' ':
                result.append(chars[i])
                i += 1
            # add a single space if more words follow
            while i < n and chars[i] == ' ':
                i += 1
            if i < n:
                result.append(' ')
        return ''.join(result)
