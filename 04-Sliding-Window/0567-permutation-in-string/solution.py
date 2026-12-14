class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        if n > m:
            return False
        # diff[i] = count in s1 - count in current window of s2
        diff = [0] * 26
        for ch in s1:
            diff[ord(ch) - ord('a')] += 1
        for i in range(n):
            diff[ord(s2[i]) - ord('a')] -= 1
        # number of positions where diff == 0
        matches = sum(1 for x in diff if x == 0)
        if matches == 26:
            return True
        for i in range(n, m):
            left = ord(s2[i - n]) - ord('a')
            right = ord(s2[i]) - ord('a')
            # add left char back (increment diff)
            if diff[left] == 0:
                matches -= 1
            diff[left] += 1
            if diff[left] == 0:
                matches += 1
            # remove right char (decrement diff)
            if diff[right] == 0:
                matches -= 1
            diff[right] -= 1
            if diff[right] == 0:
                matches += 1
            if matches == 26:
                return True
        return False
