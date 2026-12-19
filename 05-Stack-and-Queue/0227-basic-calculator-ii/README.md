# 227. Basic Calculator II

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Stack (or constant space) evaluation with precedence |
| **LeetCode** | [Open problem](https://leetcode.com/problems/basic-calculator-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s` which represents an expression, evaluate this expression and return its value. 

The integer division should truncate toward zero.

You may assume that the given expression is always valid. All intermediate results will be in the range of `[-2^31, 2^31 - 1]`.

**Note:** You are not allowed to use any built-in function which evaluates strings as mathematical expressions, such as `eval()`.

 

**Example 1:**

```
Input: s = "3+2*2"
Output: 7
```
**Example 2:**

```
Input: s = " 3/2 "
Output: 1
```
**Example 3:**

```
Input: s = " 3+5 / 2 "
Output: 5
```

 

**Constraints:**

	- `1 <= s.length <= 3 * 10^5`

	- `s` consists of integers and operators `('+', '-', '*', '/')` separated by some number of spaces.

	- `s` represents a valid expression.

	- All the integers in the expression are non-negative integers in the range `[0, 2^31 - 1]`.

	- The answer is **guaranteed** to fit in a **32-bit integer**.

---

## Brute Force

Parse the expression and compute using two passes or evaluate each operator in order, leading to O(n^2) time due to repeated scanning.

## Intuition

By scanning once and handling * and / immediately, we can keep the last number ready for addition/subtraction, **leveraging operator precedence** without an explicit stack.

## Optimal Approach

Use a **single pass** while maintaining a **current number**, a **previous number** (the last value to be added/subtracted), and a running **result**; apply * and / on the fly and defer + and -.

## Step-by-Step Algorithm

1. **Initialize** result = 0, prev = 0, cur = 0, sign = '+'
2. **Iterate** over each character (including a sentinel '+') ignoring spaces
3. **Build** cur by accumulating digits
4. When an operator or end is reached, **process** based on previous sign:
5. • '+' → result += prev; prev = cur
6. • '-' → result += prev; prev = -cur
7. • '*' → prev = prev * cur
8. • '/' → prev = int(prev / cur) (truncates toward zero)
9. **Reset** cur to 0 and update sign to current operator
10. After the loop, **add** the last prev to result and return result

## Dry Run

- s = "3+2*2"
- i=0 char='3' → cur=3
- i=1 char='+' → sign='+', result+=0, prev=3, cur=0, sign='+'
- i=2 char='2' → cur=2
- i=3 char='*' → sign='+', result+=3, prev=2, cur=0, sign='*'
- i=4 char='2' → cur=2
- end sentinel → sign='*', prev=2*2=4
- final result = 3 + 4 = 7

---

## Code

```python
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
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited once. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Expression with leading/trailing spaces
- Multiple digit numbers
- Division truncating toward zero for negative results
- Only one number without operators

---

## Interview Tips

- Clarify operator precedence and integer division rules before coding.
- Mention that you can avoid an explicit stack by keeping a running previous term.
- Explain how int(a/b) in Python truncates toward zero for both positive and negative values.

## Follow-up Questions

- How would you extend the solution to support parentheses?
- Can you modify the algorithm to handle floating‑point numbers?

## Key Takeaways

- **Single‑pass evaluation** with a previous term handles * and / immediately.
- **Deferred addition/subtraction** simplifies precedence without a stack.
- **Truncating division** can be achieved with int(a/b) in Python.

## Related Problems

- Basic Calculator I
- Basic Calculator III
- Evaluate Reverse Polish Notation
- Expression Add Operators

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
