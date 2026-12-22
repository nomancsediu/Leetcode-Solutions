# 74. Search a 2D Matrix

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search on Flattened Index |
| **LeetCode** | [Open problem](https://leetcode.com/problems/search-a-2d-matrix/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an `m x n` integer matrix `matrix` with the following two properties:

	- Each row is sorted in non-decreasing order.

	- The first integer of each row is greater than the last integer of the previous row.

Given an integer `target`, return `true` if `target` is in `matrix` or `false` otherwise.

You must write a solution in `O(log(m * n))` time complexity.

 

**Example 1:**

```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true
```

**Example 2:**

```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false
```

 

**Constraints:**

	- `m == matrix.length`

	- `n == matrix[i].length`

	- `1 <= m, n <= 100`

	- `-10^4 <= matrix[i][j], target <= 10^4`

---

## Brute Force

Iterate over every element and compare with target, O(m*n) time

## Intuition

Because each row is sorted and the first element of a row is larger than the last element of the previous row, the whole matrix can be viewed as a single sorted 1‑D array. **Binary search** on this virtual array will locate the target in logarithmic time.

## Optimal Approach

Use **binary search** on the index range [0, m*n‑1] and map each mid index back to a matrix cell via row = mid // n and col = mid % n.

## Step-by-Step Algorithm

1. Let m = number of rows, n = number of columns.
2. Initialize low = 0, high = m*n - 1.
3. While low <= high: compute mid = (low + high)//2, map to matrix[mid//n][mid%n].
4. If the value equals target return True; if less, set low = mid + 1; else set high = mid - 1.
5. If loop ends, return False.

## Dry Run

- matrix=[[1,3,5,7],[10,11,16,20],[23,30,34,60]], target=13, m=3,n=4, low=0,high=11
- mid=5 -> row=1,col=1 -> matrix[1][1]=11 <13 => low=6
- mid=8 -> row=2,col=0 -> matrix[2][0]=23 >13 => high=7
- mid=6 -> row=1,col=2 -> matrix[1][2]=16 >13 => high=5
- loop ends, return False

---

## Code

```python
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
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log(m*n))` | Binary search halves the search space each iteration |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size |

## Edge Cases

- Empty matrix (though constraints guarantee at least 1x1)
- Single row or single column
- Target smaller than first element or larger than last element

---

## Interview Tips

- Clarify the matrix properties and why they allow treating it as a sorted 1‑D array
- Mention converting 1‑D index to 2‑D coordinates with division/modulo
- Discuss handling of potential overflow when computing mid (use low + (high-low)//2)
- State the time and space complexities explicitly

## Follow-up Questions

- Can you modify the solution to return the position of the target?
- How would you handle a matrix where rows are sorted but not strictly greater than previous row's last element?
- What if the matrix is extremely large and cannot fit in memory?

## Key Takeaways

- When a 2‑D structure has a global ordering, **flatten it** conceptually and apply **binary search**
- Mapping between 1‑D index and 2‑D coordinates uses **division and modulo**
- Binary search gives O(log N) time with O(1) extra space

## Related Problems

- Search a 2D Matrix II
- Kth Smallest Element in a Sorted Matrix
- Find the Duplicate Number
- Median of Two Sorted Arrays

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
