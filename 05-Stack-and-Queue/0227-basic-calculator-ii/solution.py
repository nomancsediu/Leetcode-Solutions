class Solution:
    def calculate(self, s: str) -> int:
        # Remove spaces for easier handling, but we will also skip them during scan
        n = len(s)
        cur = 0          # current number being built
        prev = 0         # last term to be added/subtracted to result
        result = 0       # accumulated result of processed + and - terms
        sign = '+'       # previous operator, assume '+' before first number
        i = 0
        while i < n:
            ch = s[i]
            if ch.isdigit():
                cur = cur * 10 + int(ch)
            # if ch is an operator or we are at the end, process the previous sign
            if (not ch.isdigit() and ch != ' ') or i == n - 1:
                if sign == '+':
                    result += prev
                    prev = cur
                elif sign == '-':
                    result += prev
                    prev = -cur
                elif sign == '*':
                    prev = prev * cur
                elif sign == '/':
                    # Python division truncates toward negative infinity, so we cast to int for truncation toward zero
                    prev = int(prev / cur)
                sign = ch
                cur = 0
            i += 1
        result += prev
        return result
