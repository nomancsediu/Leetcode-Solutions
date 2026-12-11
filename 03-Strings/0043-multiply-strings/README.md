# 43. Multiply Strings

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Elementary school multiplication (digit array) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/multiply-strings/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two non-negative integers `num1` and `num2` represented as strings, return the product of `num1` and `num2`, also represented as a string.

**Note:** You must not use any built-in BigInteger library or convert the inputs to integer directly.

 

**Example 1:**

```
Input: num1 = "2", num2 = "3"
Output: "6"
```
**Example 2:**

```
Input: num1 = "123", num2 = "456"
Output: "56088"
```

 

**Constraints:**

	- `1 <= num1.length, num2.length <= 200`

	- `num1` and `num2` consist of digits only.

	- Both `num1` and `num2` do not contain any leading zero, except the number `0` itself.

---

## Brute Force

Simulate multiplication by converting strings to integers and using built‑in multiplication, which is O(n*m) but relies on big‑int support, not allowed.

## Intuition

The product of two numbers can be built **digit by digit** just like manual multiplication. Each digit of num1 multiplies each digit of num2, and the partial results are placed at positions determined by their place values, then summed with carries. This avoids any big‑integer conversion and runs in linear time relative to the total number of digits.

## Optimal Approach

Use **array based multiplication** (also called grade‑school algorithm) with a result array of length n+m to store intermediate sums, then normalize carries.

## Step-by-Step Algorithm

1. Initialize an integer array `res` of size `len(num1)+len(num2)` filled with 0.
2. Iterate `i` from the last index of `num1` to 0 and `j` from the last index of `num2` to 0; compute `product = (num1[i]-'0')*(num2[j]-'0')` and add to `res[i+j+1]`.
3. After each inner multiplication, propagate the carry: `res[i+j] += res[i+j+1]//10` and `res[i+j+1] %= 10`.
4. Skip leading zeros in `res` and convert the remaining digits to a string to obtain the answer.

## Dry Run

- num1="123", num2="456"
- res size = 6 → [0,0,0,0,0,0]
- i=2('3'), j=2('6'): prod=18 → res[5]+=18 → [0,0,0,0,0,18] → carry: res[4]+=1, res[5]=8 → [0,0,0,0,1,8]
- i=2, j=1('5'): prod=15 → res[4]+=15 → [0,0,0,0,16,8] → carry: res[3]+=1, res[4]=6 → [0,0,0,1,6,8]
- continue similarly; final res = [0,5,6,0,8,8] → skip leading 0 → "56088"

---

## Code

```python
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
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n*m)` | We multiply each digit of num1 with each digit of num2 once. |
| **Space** | `O(n+m)` | The result array holds at most len(num1)+len(num2) digits. |

## Edge Cases

- Either input is "0" → return "0"
- Very long strings up to 200 digits
- One of the numbers has length 1
- Result has leading zeros that must be trimmed

---

## Interview Tips

- Clarify that you cannot use Python's int conversion and must work with strings only.
- Explain the manual multiplication analogy before coding.
- Mention handling of carry and trimming leading zeros explicitly.
- State the time and space complexities clearly.

## Follow-up Questions

- Can you improve the solution to O(n log n) using FFT?
- How would you modify the algorithm to multiply numbers in a different base?
- What if the inputs were extremely large (millions of digits) – discuss memory constraints.

## Key Takeaways

- **Grade‑school multiplication** works for arbitrary‑length numbers when using arrays.
- Proper **carry handling** and **index mapping** (i+j+1) are crucial.
- Always **trim leading zeros** before forming the final string.

## Related Problems

- Add Strings
- Multiply Strings (Hard)
- Number of Ways to Paint N × 3 Grid
- String to Integer (atoi)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
