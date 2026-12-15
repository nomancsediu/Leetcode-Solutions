class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        # frequency map for fruit types inside the current window
        freq = {}
        left = 0
        max_len = 0
        for right, fruit in enumerate(fruits):
            freq[fruit] = freq.get(fruit, 0) + 1
            # shrink window until we have at most 2 distinct types
            while len(freq) > 2:
                left_fruit = fruits[left]
                freq[left_fruit] -= 1
                if freq[left_fruit] == 0:
                    del freq[left_fruit]
                left += 1
            # update answer
            max_len = max(max_len, right - left + 1)
        return max_len
