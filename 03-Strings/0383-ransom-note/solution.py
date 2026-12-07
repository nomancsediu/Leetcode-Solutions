class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # frequency array for 26 lowercase letters
        cnt = [0] * 26
        for ch in magazine:
            cnt[ord(ch) - ord('a')] += 1
        for ch in ransomNote:
            idx = ord(ch) - ord('a')
            cnt[idx] -= 1
            if cnt[idx] < 0:
                return False
        return True
