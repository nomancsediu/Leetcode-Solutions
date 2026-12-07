# 13. Roman to Integer

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Hash Map lookup with greedy scan |
| **LeetCode** | [Open problem](https://leetcode.com/problems/roman-to-integer/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Roman numerals are represented by seven different symbols: `I`, `V`, `X`, `L`, `C`, `D` and `M`.

```
Symbol       Value
I             1
V             5
X             10
L             50
C             100
D             500
M             1000
```

For example, `2` is written as `II` in Roman numeral, just two ones added together. `12` is written as `XII`, which is simply `X + II`. The number `27` is written as `XXVII`, which is `XX + V + II`.

Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not `IIII`. Instead, the number four is written as `IV`. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as `IX`. There are six instances where subtraction is used:

	- `I` can be placed before `V` (5) and `X` (10) to make 4 and 9. 

	- `X` can be placed before `L` (50) and `C` (100) to make 40 and 90. 

	- `C` can be placed before `D` (500) and `M` (1000) to make 400 and 900.

Given a roman numeral, convert it to an integer.

 

**Example 1:**

```
Input: s = "III"
Output: 3
Explanation: III = 3.
```

**Example 2:**

```
Input: s = "LVIII"
Output: 58
Explanation: L = 50, V= 5, III = 3.
```

**Example 3:**

```
Input: s = "MCMXCIV"
Output: 1994
Explanation: M = 1000, CM = 900, XC = 90 and IV = 4.
```

 

**Constraints:**

	- `1 <= s.length <= 15`

	- `s` contains only the characters `('I', 'V', 'X', 'L', 'C', 'D', 'M')`.

	- It is **guaranteed** that `s` is a valid roman numeral in the range `[1, 3999]`.

---

## Brute Force

Iterate over all possible substrings and match against a table of Roman numerals, leading to O(n^2) time

## Intuition

The value of a Roman numeral is the sum of each symbol, except when a smaller value appears before a larger one, it should be **subtracted**. By scanning left‑to‑right and looking one step ahead we can decide whether to add or subtract the current symbol in **O(1)** time per character.

## Optimal Approach

Use a **hash map** to store symbol values and a single pass greedy scan that **adds** the current value if it is >= the next value, otherwise **subtracts** it.

## Step-by-Step Algorithm

1. Create a dictionary mapping each Roman character to its integer value.
2. Initialize result = 0.
3. Iterate index i from 0 to len(s)-1: compare value(s[i]) with value(s[i+1]) if i+1 exists; if current >= next, add current to result, else subtract current.
4. After the loop, add the value of the last character (or handle it inside the loop).
5. Return the accumulated result.

## Dry Run

- s = "MCMXCIV"
- i=0: 'M'(1000) >= 'C'(100) → add 1000, result=1000
- i=1: 'C'(100) < 'M'(1000) → subtract 100, result=900
- i=2: 'M'(1000) >= 'X'(10) → add 1000, result=1900
- i=3: 'X'(10) < 'C'(100) → subtract 10, result=1890
- i=4: 'C'(100) >= 'I'(1) → add 100, result=1990
- i=5: 'I'(1) < 'V'(5) → subtract 1, result=1989
- i=6: last char 'V'(5) → add 5, result=1994

---

## Code

```python
class Solution:
    def romanToInt(self, s: str) -> int:
        # Mapping of single Roman symbols to their integer values
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        n = len(s)
        for i in range(n - 1):
            cur = values[s[i]]
            nxt = values[s[i + 1]]
            # If current value is less than next, it must be subtracted
            if cur < nxt:
                total -= cur
            else:
                total += cur
        # Add the value of the last character
        total += values[s[-1]]
        return total
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is processed once |
| **Space** | `O(1)` | Only a fixed-size dictionary and a few variables are used |

## Edge Cases

- Single character strings like "I"
- Maximum length with repeated symbols like "MMMCMXCIX"
- Subtractive pairs at the end, e.g., "IV"

---

## Interview Tips

- Clarify that the input is guaranteed to be a valid Roman numeral, so no extra validation is needed.
- Explain why looking only one character ahead is sufficient because subtraction only occurs with the immediate next larger symbol.
- Mention that the hash map gives O(1) lookup for symbol values.
- If asked, discuss how to extend the solution for larger ranges or custom numeral systems.

## Follow-up Questions

- How would you convert an integer back to a Roman numeral?
- Can you handle invalid inputs and return an error?
- What if the numeral system allowed subtractive notation with more than one preceding symbol?

## Key Takeaways

- **Hash map** for constant‑time symbol lookup
- **Greedy one‑pass** scan handling add vs subtract based on next character
- **Subtractive rule** only involves the immediate next symbol

## Related Problems

- Integer to Roman
- Roman Numeral Validator
- Convert Integer to English Words
- Longest Common Prefix

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
