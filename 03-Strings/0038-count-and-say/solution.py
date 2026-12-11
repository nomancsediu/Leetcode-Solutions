class Solution:
    def countAndSay(self, n: int) -> str:
        # Base case
        result = "1"
        # Build terms iteratively from 2 to n
        for _ in range(2, n + 1):
            builder = []
            i = 0
            while i < len(result):
                count = 1
                # Count consecutive identical digits
                while i + 1 < len(result) and result[i] == result[i + 1]:
                    i += 1
                    count += 1
                # Append count and the digit
                builder.append(str(count))
                builder.append(result[i])
                i += 1
            result = "".join(builder)
        return result
