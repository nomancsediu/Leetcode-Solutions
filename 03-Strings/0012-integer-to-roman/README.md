# 12. Integer to Roman

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Greedy mapping |
| **LeetCode** | [Open problem](https://leetcode.com/problems/integer-to-roman/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Seven different symbols represent Roman numerals with the following values:

	
		
			Symbol
			Value
		
	
	
		
			I
			1
		
		
			V
			5
		
		
			X
			10
		
		
			L
			50
		
		
			C
			100
		
		
			D
			500
		
		
			M
			1000
		
	

Roman numerals are formed by appending the conversions of decimal place values from highest to lowest. Converting a decimal place value into a Roman numeral has the following rules:

	- If the value does not start with 4 or 9, select the symbol of the maximal value that can be subtracted from the input, append that symbol to the result, subtract its value, and convert the remainder to a Roman numeral.

	- If the value starts with 4 or 9 use the **subtractive form** representing one symbol subtracted from the following symbol, for example, 4 is 1 (`I`) less than 5 (`V`): `IV` and 9 is 1 (`I`) less than 10 (`X`): `IX`. Only the following subtractive forms are used: 4 (`IV`), 9 (`IX`), 40 (`XL`), 90 (`XC`), 400 (`CD`) and 900 (`CM`).

	- Only powers of 10 (`I`, `X`, `C`, `M`) can be appended consecutively at most 3 times to represent multiples of 10. You cannot append 5 (`V`), 50 (`L`), or 500 (`D`) multiple times. If you need to append a symbol 4 times use the **subtractive form**.

Given an integer, convert it to a Roman numeral.

 

**Example 1:**

**Input:** num = 3749

**Output:** "MMMDCCXLIX"

**Explanation:**

```
3000 = MMM as 1000 (M) + 1000 (M) + 1000 (M)
 700 = DCC as 500 (D) + 100 (C) + 100 (C)
  40 = XL as 10 (X) less of 50 (L)
   9 = IX as 1 (I) less of 10 (X)
Note: 49 is not 1 (I) less of 50 (L) because the conversion is based on decimal places
```

**Example 2:**

**Input:** num = 58

**Output:** "LVIII"

**Explanation:**

```
50 = L
 8 = VIII
```

**Example 3:**

**Input:** num = 1994

**Output:** "MCMXCIV"

**Explanation:**

```
1000 = M
 900 = CM
  90 = XC
   4 = IV
```

 

**Constraints:**

	- `1 <= num <= 3999`

---

## Brute Force

Iterate from 1 to num, converting each integer to Roman by checking each digit place; O(num) time, O(1) space

## Intuition

The Roman system is built from a fixed set of symbol-value pairs that are ordered from largest to smallest, so we can **greedily** take the biggest possible symbol at each step, including the subtractive forms, to construct the numeral efficiently.

## Optimal Approach

Use a **greedy** approach with a pre‑ordered list of value‑symbol pairs (including 900, 400, 90, 40, 9, 4). Repeatedly subtract the largest fitting value and append its symbol.

## Step-by-Step Algorithm

1. Create an ordered list of tuples [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")].
2. Initialize an empty result string.
3. Iterate over the list; while the current value ≤ num, append its symbol to the result and subtract the value from num.
4. Continue until num becomes 0, then return the result.

## Dry Run

- num=58 → start with (1000,"M") not ≤58, skip; … (50,"L") ≤58 → result="L", num=8; (40,"XL") >8 skip; (10,"X") >8 skip; (9,"IX") >8 skip; (5,"V") ≤8 → result="LV", num=3; (4,"IV") >3 skip; (1,"I") ≤3 → result="LVI", num=2; repeat → result="LVII", num=1; repeat → result="LVIII", num=0.

---

## Code

```python
class Solution:
    def intToRoman(self, num: int) -> str:
        # Ordered value-symbol pairs, including subtractive forms
        vals = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        res = []
        for value, symbol in vals:
            # Append as many symbols as fit
            while num >= value:
                res.append(symbol)
                num -= value
            if num == 0:
                break
        return "".join(res)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(1)` | The list of symbols has constant size (13), so the loop runs a bounded number of iterations regardless of input magnitude. |
| **Space** | `O(1)` | Only a few variables and the output string are used; no extra data structures grow with input. |

## Edge Cases

- num=1 → "I"
- num=4 → "IV"
- num=9 → "IX"
- num=3999 → "MMMCMXCIX"

---

## Interview Tips

- Mention the fixed Roman numeral rules and why a greedy choice is optimal.
- Explain the inclusion of subtractive pairs in the mapping to simplify the algorithm.
- State that the algorithm runs in constant time because the mapping size is constant.
- Clarify handling of the upper bound 3999 (no need for overline notation).

## Follow-up Questions

- How would you convert a Roman numeral back to an integer?
- Can you extend the solution to support numbers larger than 3999 using overline notation?
- What if the input string is malformed—how would you validate it?

## Key Takeaways

- **Greedy** works when the problem has a canonical ordered set of choices.
- Pre‑compute **value‑symbol pairs** (including special cases) to avoid complex conditionals.
- Constant‑size lookup leads to **O(1)** time for bounded‑range inputs.

## Related Problems

- Integer to Roman (LeetCode 12)
- Roman to Integer (LeetCode 13)
- Convert Binary Number in a Linked List to Integer (LeetCode 1290)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
