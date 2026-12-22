class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # dimensions
        m = len(matrix)
        n = len(matrix[0]) if m else 0
        low, high = 0, m * n - 1
        while low <= high:
            mid = low + (high - low) // 2  # avoid overflow
            row, col = divmod(mid, n)
            val = matrix[row][col]
            if val == target:
                return True
            elif val < target:
                low = mid + 1
            else:
                high = mid - 1
        return False
