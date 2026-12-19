class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for c in num:
            # Remove larger previous digits while we still can delete
            while k and stack and stack[-1] > c:
                stack.pop()
                k -= 1
            stack.append(c)
        # If deletions remain, remove from the end (largest digits)
        if k:
            stack = stack[:-k]
        # Build result and strip leading zeros
        result = ''.join(stack).lstrip('0')
        return result if result else '0'
