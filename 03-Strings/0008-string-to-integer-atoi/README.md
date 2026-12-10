# 8. String to Integer (atoi)

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Two‑Pointer / Linear Scan |
| **LeetCode** | [Open problem](https://leetcode.com/problems/string-to-integer-atoi/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Implement the `myAtoi(string s)` function, which converts a string to a 32-bit signed integer.

The algorithm for `myAtoi(string s)` is as follows:

	- **Whitespace**: Ignore any leading whitespace (`" "`).

	- **Signedness**: Determine the sign by checking if the next character is `'-'` or `'+'`, assuming positivity if neither present.

	- **Conversion**: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the string is reached. If no digits were read, then the result is 0.

	- **Rounding**: If the integer is out of the 32-bit signed integer range `[-2^31, 2^31 - 1]`, then round the integer to remain in the range. Specifically, integers less than `-2^31` should be rounded to `-2^31`, and integers greater than `2^31 - 1` should be rounded to `2^31 - 1`.

Return the integer as the final result.

**Note:**​​​​​​​ You must not use any built-in library function that converts a string to a number (for example, `atoi`, `stoi`, `Integer.parseInt`, `int()`, `parseInt`, `Number()`). Perform the conversion manually.

 

**Example 1:**

**Input:** s = "42"

**Output:** 42

**Explanation:**

```
The underlined characters are what is read in and the caret is the current reader position.
Step 1: "42" (no characters read because there is no leading whitespace)
         ^
Step 2: "42" (no characters read because there is neither a '-' nor '+')
         ^
Step 3: "42" ("42" is read in)
           ^
```

**Example 2:**

**Input:** s = " -042"

**Output:** -42

**Explanation:**

```
Step 1: "   -042" (leading whitespace is read and ignored)
            ^
Step 2: "   -042" ('-' is read, so the result should be negative)
             ^
Step 3: "   -042" ("042" is read in, leading zeros ignored in the result)
               ^
```

**Example 3:**

**Input:** s = "1337c0d3"

**Output:** 1337

**Explanation:**

```
Step 1: "1337c0d3" (no characters read because there is no leading whitespace)
         ^
Step 2: "1337c0d3" (no characters read because there is neither a '-' nor '+')
         ^
Step 3: "1337c0d3" ("1337" is read in; reading stops because the next character is a non-digit)
             ^
```

**Example 4:**

**Input:** s = "0-1"

**Output:** 0

**Explanation:**

```
Step 1: "0-1" (no characters read because there is no leading whitespace)
         ^
Step 2: "0-1" (no characters read because there is neither a '-' nor '+')
         ^
Step 3: "0-1" ("0" is read in; reading stops because the next character is a non-digit)
          ^
```

**Example 5:**

**Input:** s = "words and 987"

**Output:** 0

**Explanation:**

Reading stops at the first non-digit character 'w'.

 

**Constraints:**

	- `0 <= s.length <= 200`

	- `s` consists of English letters (lower-case and upper-case), digits (`0 - 9`), `' '`, `'+'`, `'-'`, and `'.'`.

---

## Brute Force

Scan the string character by character and build the number using string slicing and int conversion, which is O(n) but uses disallowed library calls.

## Intuition

We only need a single pass over the characters: first skip spaces, then record an optional sign, then accumulate digits while ignoring leading zeros. **Overflow** can be detected on the fly by comparing against the 32‑bit limits.

## Optimal Approach

Use a **linear scan** with two pointers (index and end) and manual digit accumulation, handling sign and overflow without any extra data structures.

## Step-by-Step Algorithm

1. **Skip leading whitespace** using a while loop.
2. **Read optional sign** and set a multiplier (1 or -1).
3. **Skip leading zeros** before the first non‑zero digit.
4. **Accumulate digits**: for each digit, update result = result*10 + digit, checking overflow before the multiplication.
5. **Clamp** the result to the 32‑bit signed range if overflow occurred.
6. **Return** sign * result.

## Dry Run

- Input: "  -042abc"
- Skip spaces → index at '-', sign = -1.
- Skip leading zeros after sign → index at '4'.
- Digit '4': result=4.
- Digit '2': result=4*10+2=42.
- Next char 'a' stops loop.
- Apply sign: -42, within range → return -42.

---

## Code

```python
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
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is examined at most once. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Empty string or only spaces → 0
- String with no digits after sign/whitespace → 0
- Overflow positive: "91283472332" → 2147483647
- Overflow negative: "-91283472332" → -2147483648
- Leading zeros: "00000123" → 123
- Sign without digits: "+" or "-" → 0

---

## Interview Tips

- Clarify handling of whitespace, sign, and overflow before coding.
- Mention that you will check overflow before it happens to avoid Python's big‑int side effects.
- Explain why you skip leading zeros – they don't affect the numeric value but simplify overflow checks.
- State the time and space complexities explicitly.

## Follow-up Questions

- How would you modify the solution to support different bases (e.g., hexadecimal)?
- Can you implement the same logic without using any multiplication?

## Key Takeaways

- **Linear scan** is enough for parsing problems.
- Detect **overflow** during accumulation, not after.
- Always handle **edge cases** like empty input, only sign, or leading zeros.

## Related Problems

- String to Integer (atoi) – LeetCode 8
- Reverse Integer – LeetCode 7
- Valid Number – LeetCode 65
- Longest Substring Without Repeating Characters – LeetCode 3

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
