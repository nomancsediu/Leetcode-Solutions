# 6. Zigzag Conversion

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Row-wise Simulation |
| **LeetCode** | [Open problem](https://leetcode.com/problems/zigzag-conversion/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

The string `"PAYPALISHIRING"` is written in a zigzag pattern on a given number of rows like this: (you may want to display this pattern in a fixed font for better legibility)

```
P   A   H   N
A P L S I I G
Y   I   R
```

And then read line by line: `"PAHNAPLSIIGYIR"`

Write the code that will take a string and make this conversion given a number of rows:

```
string convert(string s, int numRows);
```

 

**Example 1:**

```
Input: s = "PAYPALISHIRING", numRows = 3
Output: "PAHNAPLSIIGYIR"
```

**Example 2:**

```
Input: s = "PAYPALISHIRING", numRows = 4
Output: "PINALSIGYAHRPI"
Explanation:
P     I    N
A   L S  I G
Y A   H R
P     I
```

**Example 3:**

```
Input: s = "A", numRows = 1
Output: "A"
```

 

**Constraints:**

	- `1 <= s.length <= 1000`

	- `s` consists of English letters (lower-case and upper-case), `','` and `'.'`.

	- `1 <= numRows <= 1000`

---

## Brute Force

Simulate the full zigzag grid with a 2D array and then read row by row; O(n·numRows) time and O(n·numRows) space.

## Intuition

The characters follow a repeating **cycle** of length 2·numRows‑2. Within each cycle the first and last rows get a single character, while the middle rows get two characters placed at symmetric positions. By iterating once and appending characters to the appropriate row strings we can rebuild the final order without building the whole grid.

## Optimal Approach

Use **row buffers** (a list of strings) and a direction flag to walk down and up the rows while scanning the input once.

## Step-by-Step Algorithm

1. **Initialize** an array of empty strings for each row (or a list of StringIO).
2. **Handle** the trivial case where numRows is 1 by returning the original string.
3. **Iterate** over each character, appending it to the current row buffer.
4. **Change** direction when the top or bottom row is reached (toggle a down/up flag).
5. **Move** the current row index accordingly (row += 1 or row -= 1).
6. **After** processing all characters, concatenate all row buffers to obtain the result.

## Dry Run

- s='PAYPAL', numRows=3 → rows=['','', ''] , cur=0, down=True
- P → rows[0]='P', cur=1
- A → rows[1]='A', cur=2
- Y → rows[2]='Y', cur=1, down=False (bottom reached)
- P → rows[1]='AP', cur=0
- A → rows[0]='PA', cur=1, down=True (top reached)
- L → rows[1]='APL', cur=2
- Result = 'PA' + 'APL' + 'Y' = 'PAAPLY'

---

## Code

```python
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
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited exactly once. |
| **Space** | `O(numRows)` | We store one string per row; total extra space is proportional to the number of rows. |

## Edge Cases

- numRows == 1
- numRows >= len(s)
- Empty string (not possible per constraints)
- String with non‑alphabetic characters

---

## Interview Tips

- State the cycle length 2·numRows‑2 early to show you understand the pattern.
- Mention that you can use a list of StringIO for O(1) append instead of string concatenation.
- Clarify handling of numRows==1 to avoid division by zero in cycle calculation.

## Follow-up Questions

- Can you modify the solution to work in-place with O(1) extra space?
- How would you adapt the algorithm for streaming input where the length is unknown?

## Key Takeaways

- **Cycle detection** for periodic patterns
- **Row‑wise aggregation** instead of building a full matrix
- Toggle direction flag for back‑and‑forth traversal

## Related Problems

- Spiral Matrix
- Reverse String
- Encode and Decode Strings
- String Compression

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
