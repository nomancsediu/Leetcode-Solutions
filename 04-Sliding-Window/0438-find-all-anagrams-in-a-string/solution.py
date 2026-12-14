class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        # Edge case
        if len(p) > len(s):
            return []
        # Frequency arrays for 26 lowercase letters
        need = [0] * 26
        win = [0] * 26
        for ch in p:
            need[ord(ch) - ord('a')] += 1
        # Initialize the first window
        for i in range(len(p)):
            win[ord(s[i]) - ord('a')] += 1
        res = []
        if win == need:
            res.append(0)
        # Slide the window
        for i in range(len(p), len(s)):
            # add new char
            win[ord(s[i]) - ord('a')] += 1
            # remove old char
            win[ord(s[i - len(p)]) - ord('a')] -= 1
            if win == need:
                res.append(i - len(p) + 1)
        return res
