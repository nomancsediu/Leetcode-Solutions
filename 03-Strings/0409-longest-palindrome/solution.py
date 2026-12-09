class Solution:
    def longestPalindrome(self, s: str) -> int:
        # Count frequency of each character
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        length = 0
        odd_found = False
        for cnt in freq.values():
            # Add the largest even number <= cnt
            length += (cnt // 2) * 2
            if cnt % 2 == 1:
                odd_found = True
        # If any odd count exists, we can place one character in the center
        if odd_found:
            length += 1
        return length
