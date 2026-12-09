# 151. Reverse Words in a String

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Two Pointers / In‑place Reversal |
| **LeetCode** | [Open problem](https://leetcode.com/problems/reverse-words-in-a-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an input string `s`, reverse the order of the **words**.

A **word** is defined as a sequence of non-space characters. The **words** in `s` will be separated by at least one space.

Return a string of the words in reverse order concatenated by a single space.

**Note** that `s` may contain leading or trailing spaces or multiple spaces between two words. The returned string should only have a single space separating the words. Do not include any extra spaces.

 

**Example 1:**

```
Input: s = "the sky is blue"
Output: "blue is sky the"
```

**Example 2:**

```
Input: s = "  hello world  "
Output: "world hello"
Explanation: Your reversed string should not contain leading or trailing spaces.
```

**Example 3:**

```
Input: s = "a good   example"
Output: "example good a"
Explanation: You need to reduce multiple spaces between two words to a single space in the reversed string.
```

 

**Constraints:**

	- `1 <= s.length <= 10^4`

	- `s` contains English letters (upper-case and lower-case), digits, and spaces `' '`.

	- There is **at least one** word in `s`.

 

Follow-up: **If the string data type is mutable in your language, can you solve it in-place** with O(1)` extra space?

---

## Brute Force

Split the string by spaces, filter empty tokens, reverse the list and join – O(n) time and O(n) extra space for the list of words.

## Intuition

The string can be treated as a character array; by **reversing the whole string** we bring the words into reverse order but each word itself becomes reversed. A second pass that **reverses each individual word** restores the correct word orientation while preserving the overall reversed order.

## Optimal Approach

Use **two‑pointer** scanning on the character array: first reverse the entire array, then iterate to find word boundaries and reverse each word in place. This yields O(1) extra space.

## Step-by-Step Algorithm

1. Convert the input string to a list of characters (mutable).
2. Reverse the entire list in place using two pointers.
3. Initialize an index i=0 and scan the list; when a non‑space character is found, mark the start of a word.
4. Continue until a space or end is reached, then reverse the sub‑list from start to end‑1; repeat until the end of the array.
5. Finally, build the result by joining the list, stripping leading/trailing spaces and collapsing multiple spaces into a single space (or alternatively, while scanning skip extra spaces).

## Dry Run

- s = "  hello   world  "
- list = [' ',' ','h','e','l','l','o',' ',' ',' ','w','o','r','l','d',' ',' ']
- After full reversal: [' ',' ','d','l','r','o','w',' ',' ',' ','o','l','l','e','h',' ',' ']
- Reverse word "dlrow" (indices 2‑6) → "world"
- Reverse word "olleh" (indices 10‑14) → "hello"
- Result list: [' ',' ','w','o','r','l','d',' ',' ',' ','h','e','l','l','o',' ',' ']
- Trim and collapse spaces → "world hello"

---

## Code

```python
class Solution:
    def reverseWords(self, s: str) -> str:
        # Convert to mutable list of characters
        chars = list(s)
        n = len(chars)
        # Helper to reverse a sub‑list in place
        def reverse(l, r):
            while l < r:
                chars[l], chars[r] = chars[r], chars[l]
                l += 1
                r -= 1
        # 1. Reverse the whole string
        reverse(0, n - 1)
        # 2. Reverse each word
        i = 0
        while i < n:
            # skip spaces
            if chars[i] == ' ':
                i += 1
                continue
            start = i
            while i < n and chars[i] != ' ':
                i += 1
            end = i - 1
            reverse(start, end)
        # 3. Build result while collapsing multiple spaces
        result = []
        i = 0
        while i < n:
            # skip leading spaces
            while i < n and chars[i] == ' ':
                i += 1
            if i >= n:
                break
            # collect a word
            while i < n and chars[i] != ' ':
                result.append(chars[i])
                i += 1
            # add a single space if more words follow
            while i < n and chars[i] == ' ':
                i += 1
            if i < n:
                result.append(' ')
        return ''.join(result)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited a constant number of times during the two reversals and the final scan. |
| **Space** | `O(1)` | We modify the character array in place and use only a few integer variables. |

## Edge Cases

- String with only spaces and one word (e.g., "   a   ")
- Multiple consecutive spaces between words
- Leading and trailing spaces
- String consisting of a single word without spaces

---

## Interview Tips

- Mention that Python strings are immutable, so we first convert to a list to achieve O(1) extra space in the algorithmic sense.
- Explain how reversing twice (whole string then each word) restores correct order and why it works.
- Clarify handling of multiple spaces by skipping them while scanning or by post‑processing the final string.
- If asked for pure O(1) without extra list, discuss using character array manipulation in languages where strings are mutable (C/C++/Java char[]).

## Follow-up Questions

- Can you implement the solution without converting to a list, using only built‑in string operations?
- How would you adapt the algorithm to handle Unicode whitespace characters?
- What if the input is a stream of characters rather than a full string?

## Key Takeaways

- **Two‑pointer reversal** is a powerful technique for in‑place string transformations.
- Reversing the whole structure first and then fixing sub‑structures (words) often simplifies problems.
- When dealing with mutable vs immutable strings, converting to a char array lets you achieve O(1) auxiliary space.

## Related Problems

- Reverse String
- Reverse Words in a String III
- Minimum Window Substring
- String Compression

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
