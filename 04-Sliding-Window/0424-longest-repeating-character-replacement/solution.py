class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0] * 26  # frequency of each uppercase letter in current window
        left = 0
        max_count = 0  # count of most frequent char in window
        max_len = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - ord('A')
            freq[idx] += 1
            # update the max frequency seen so far in this window
            if freq[idx] > max_count:
                max_count = freq[idx]
            # if changes needed exceed k, shrink from left
            while (right - left + 1) - max_count > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left += 1
                # note: max_count may be stale but does not affect correctness
            # update answer
            current_len = right - left + 1
            if current_len > max_len:
                max_len = current_len
        return max_len
