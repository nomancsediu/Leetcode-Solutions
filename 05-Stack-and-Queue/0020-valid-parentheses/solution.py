class Solution:
    def isValid(self, s: str) -> bool:
        # Map each closing bracket to its corresponding opening bracket
        pair = {')': '(', '}': '{', ']': '['}
        stack = []
        for ch in s:
            if ch in pair.values():  # opening bracket
                stack.append(ch)
            else:  # closing bracket
                if not stack or stack[-1] != pair[ch]:
                    return False
                stack.pop()
        # Valid if no unmatched opening brackets remain
        return not stack
