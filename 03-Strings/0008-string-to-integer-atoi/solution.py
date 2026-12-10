class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        # 1. skip leading whitespace
        while i < n and s[i] == ' ':
            i += 1
        # 2. sign
        sign = 1
        if i < n and (s[i] == '+' or s[i] == '-'):
            sign = -1 if s[i] == '-' else 1
            i += 1
        # 3. skip leading zeros
        while i < n and s[i] == '0':
            i += 1
        # 4. accumulate digits
        result = 0
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord('0')
            # overflow check before adding digit
            if result > (INT_MAX - digit) // 10:
                return INT_MAX if sign == 1 else INT_MIN
            result = result * 10 + digit
            i += 1
        return sign * result
