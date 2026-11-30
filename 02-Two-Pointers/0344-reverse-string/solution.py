class Solution:
    def reverseString(self, s: list[str]) -> None:
        """Reverses the list of characters in-place.
        Do not return anything, modify s directly.
        """
        left, right = 0, len(s) - 1
        while left < right:
            # swap the characters at left and right
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
