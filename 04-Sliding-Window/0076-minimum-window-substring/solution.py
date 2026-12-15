class Solution:
    def minWindow(self, s: str, t: str) -> str:
        from collections import Counter
        if not s or not t:
            return ""
        need = Counter(t)
        required = len(need)
        left = 0
        formed = 0
        window_counts = {}
        ans = (float('inf'), None, None)  # length, left, right
        for right, ch in enumerate(s):
            window_counts[ch] = window_counts.get(ch, 0) + 1
            if ch in need and window_counts[ch] == need[ch]:
                formed += 1
            while left <= right and formed == required:
                if right - left + 1 < ans[0]:
                    ans = (right - left + 1, left, right)
                left_char = s[left]
                window_counts[left_char] -= 1
                if left_char in need and window_counts[left_char] < need[left_char]:
                    formed -= 1
                left += 1
        if ans[0] == float('inf'):
            return ""
        return s[ans[1]: ans[2] + 1]
