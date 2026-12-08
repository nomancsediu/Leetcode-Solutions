# 415. Add Strings

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Two Pointers (from right to left) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/add-strings/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two non-negative integers, `num1` and `num2` represented as string, return the sum of `num1` and `num2` as a string.

You must solve the problem without using any built-in library for handling large integers (such as `BigInteger`). You must also not convert the inputs to integers directly.

 

**Example 1:**

```
Input: num1 = "11", num2 = "123"
Output: "134"
```

**Example 2:**

```
Input: num1 = "456", num2 = "77"
Output: "533"
```

**Example 3:**

```
Input: num1 = "0", num2 = "0"
Output: "0"
```

 

**Constraints:**

	- `1 <= num1.length, num2.length <= 10^4`

	- `num1` and `num2` consist of only digits.

	- `num1` and `num2` don't have any leading zeros except for the zero itself.

---

## Brute Force

Add the two numbers by converting the whole strings to integers and using normal addition; this fails for very long inputs and is O(n) time but uses big‑int library.

## Intuition

We can simulate elementary school addition: start from the least‑significant digit of each string, add digit by digit while tracking a **carry**. Because we process each character once, the total work is linear.

## Optimal Approach

Use **two pointers** moving from the end of each string toward the front, a **carry** variable, and build the result in reverse.

## Step-by-Step Algorithm

1. Initialize pointers i = len(num1)-1, j = len(num2)-1, carry = 0, and an empty list res.
2. While i>=0 or j>=0 or carry>0, fetch digit d1 (or 0 if i<0) and d2 (or 0 if j<0).
3. Compute total = d1 + d2 + carry, append (total % 10) to res, and set carry = total // 10.
4. Decrement i and j accordingly.
5. After the loop, reverse res and join to form the answer string.

## Dry Run

- num1='456', num2='77' -> i=2, j=1, carry=0
- Step1: d1=6, d2=7, total=13 -> append '3', carry=1
- Step2: i=1,j=0 -> d1=5,d2=7,total=13 -> append '3', carry=1
- Step3: i=0,j=-1 -> d1=4,d2=0,total=5 -> append '5', carry=0
- Reverse ['3','3','5'] -> '533'

---

## Code

```python
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            d1 = ord(num1[i]) - ord('0') if i >= 0 else 0
            d2 = ord(num2[j]) - ord('0') if j >= 0 else 0
            total = d1 + d2 + carry
            res.append(chr((total % 10) + ord('0')))
            carry = total // 10
            i -= 1
            j -= 1
        return ''.join(reversed(res))
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each digit is visited at most once. |
| **Space** | `O(n)` | The result string of length at most max(len1,len2)+1 is stored. |

## Edge Cases

- Both numbers are '0'
- One string is much longer than the other
- Final carry creates an extra most‑significant digit

---

## Interview Tips

- Clarify that you cannot use int() conversion for large inputs.
- Mention handling of different lengths by treating missing digits as 0.
- Explain why building the answer in reverse avoids costly insert‑at‑0 operations.

## Follow-up Questions

- How would you modify the solution to add three or more numbers?
- Can you perform the addition in place if the result can be stored in one of the input buffers?

## Key Takeaways

- **Two‑pointer** traversal from the end is useful for digit‑wise operations.
- Maintain a **carry** variable to propagate overflow.
- Building the result in reverse and reversing at the end yields O(1) per‑append.

## Related Problems

- Add Binary
- Multiply Strings
- Reverse Integer

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
