# 58. Length of Last Word

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Two Pointers / Reverse Scan |
| **LeetCode** | [Open problem](https://leetcode.com/problems/length-of-last-word/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s` consisting of words and spaces, return the length of the **last** word in the string.

A **word** is a maximal substring consisting of non-space characters only.

 

**Example 1:**

```
Input: s = "Hello World"
Output: 5
Explanation: The last word is "World" with length 5.
```

**Example 2:**

```
Input: s = "   fly me   to   the moon  "
Output: 4
Explanation: The last word is "moon" with length 4.
```

**Example 3:**

```
Input: s = "luffy is still joyboy"
Output: 6
Explanation: The last word is "joyboy" with length 6.
```

 

**Constraints:**

	- `1 <= s.length <= 10^4`

	- `s` consists of only English letters and spaces `' '`.

	- There will be at least one word in `s`.

---

## Brute Force

Split the string by spaces and filter out empty tokens, then take the last token's length; O(n) time and O(n) extra space for the list of words.

## Intuition

The **last word** is the first non‑space sequence you encounter when scanning the string from the end. By ignoring trailing spaces and counting characters until the next space, you obtain the answer without extra storage.

## Optimal Approach

Use a **two‑pointer** (or single index) scan from the end of the string, skipping trailing spaces and then counting the characters of the last word. This yields O(1) extra space.

## Step-by-Step Algorithm

1. Initialize an index i at the last character of s.
2. Move i left while s[i] is a space to skip trailing spaces.
3. Initialize a counter length = 0.
4. While i >= 0 and s[i] is not a space, increment length and decrement i.
5. Return length.

## Dry Run

- s = "   fly me   to   the moon  "
- i starts at last index (22, a space)
- skip spaces → i becomes 21 (character 'n')
- count: length=1,i=20('o'); length=2,i=19('o'); length=3,i=18('m'); length=4,i=17(' ') stops
- return 4

---

## Code

```python
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Start from the end of the string
        i = len(s) - 1
        # Skip trailing spaces
        while i >= 0 and s[i] == ' ':
            i -= 1
        # Count characters of the last word
        length = 0
        while i >= 0 and s[i] != ' ':
            length += 1
            i -= 1
        return length
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is inspected at most once during the backward scan. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- String with only one word and no spaces
- String with trailing spaces only
- String where the last word is a single character

---

## Interview Tips

- Clarify that the input always contains at least one word, so the answer is never zero.
- Mention the naive split solution first, then propose the O(1) space scan.
- Walk through the backward scan on paper to show you handle trailing spaces correctly.

## Follow-up Questions

- How would you modify the solution to return the last word itself, not just its length?
- Can you solve it in a single pass from left to right?
- What if the string could contain Unicode whitespace characters?

## Key Takeaways

- **Two‑pointer / reverse scan** is ideal for problems asking about the last/first element in a sequence with delimiters.
- Skipping irrelevant characters (like trailing spaces) before the main work often simplifies logic.
- Achieving O(1) extra space is possible by processing the input in‑place or via index arithmetic.

## Related Problems

- String to Integer (atoi)
- Longest Word in a Dictionary
- Maximum Length of a Concatenated String with Unique Characters

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
