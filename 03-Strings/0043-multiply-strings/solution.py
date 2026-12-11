class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Edge case: if either is "0" the product is "0"
        if num1 == "0" or num2 == "0":
            return "0"
        n, m = len(num1), len(num2)
        # Result can be at most n+m digits
        res = [0] * (n + m)
        # Iterate from least significant digit to most
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                mul = (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))
                # Position i+j+1 holds the current digit
                sum_ = mul + res[i + j + 1]
                res[i + j + 1] = sum_ % 10          # current digit
                res[i + j] += sum_ // 10            # add carry to the next left position
        # Skip leading zeros
        idx = 0
        while idx < len(res) and res[idx] == 0:
            idx += 1
        # Convert remaining digits to string
        result_str = ''.join(str(d) for d in res[idx:])
        return result_str
