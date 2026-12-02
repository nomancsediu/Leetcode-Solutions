class Solution:
    def validPalindrome(self, s: str) -> bool:
        # helper to check if substring s[l:r+1] is a palindrome
        def is_pal(l: int, r: int) -> bool:
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        left, right = 0, len(s) - 1
        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                # try skipping left or right character
                return is_pal(left + 1, right) or is_pal(left, right - 1)
        return True
