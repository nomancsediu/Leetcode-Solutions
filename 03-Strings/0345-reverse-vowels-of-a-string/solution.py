class Solution:
    def reverseVowels(self, s: str) -> str:
        # Set of vowels for O(1) membership test (both cases)
        vowels = set('aeiouAEIOU')
        # Convert to list for mutable swaps
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            # Move left forward to next vowel
            while left < right and chars[left] not in vowels:
                left += 1
            # Move right backward to previous vowel
            while left < right and chars[right] not in vowels:
                right -= 1
            if left < right:
                # Swap the vowels
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return ''.join(chars)
