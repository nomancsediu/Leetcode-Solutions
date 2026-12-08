class Solution:
    def firstUniqChar(self, s: str) -> int:
        # frequency array for 26 lowercase letters
        freq = [0] * 26
        a_ord = ord('a')
        for ch in s:
            freq[ord(ch) - a_ord] += 1
        # second pass to find first unique character
        for i, ch in enumerate(s):
            if freq[ord(ch) - a_ord] == 1:
                return i
        return -1
