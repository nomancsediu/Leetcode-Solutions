class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # Trivial case: one row means the string stays the same
        if numRows == 1 or numRows >= len(s):
            return s
        # Prepare a list for each row
        rows = ['' for _ in range(numRows)]
        cur_row = 0
        down = True  # direction flag
        for ch in s:
            rows[cur_row] += ch
            # Change direction at the first or last row
            if cur_row == 0:
                down = True
            elif cur_row == numRows - 1:
                down = False
            cur_row += 1 if down else -1
        # Concatenate rows to get the final string
        return ''.join(rows)
