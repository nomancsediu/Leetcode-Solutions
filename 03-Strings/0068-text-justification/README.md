# 68. Text Justification

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Strings |
| **Pattern** | Greedy line packing with even space distribution |
| **LeetCode** | [Open problem](https://leetcode.com/problems/text-justification/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array of strings `words` and a width `maxWidth`, format the text such that each line has exactly `maxWidth` characters and is fully (left and right) justified.

You should pack your words in a greedy approach; that is, pack as many words as you can in each line. Pad extra spaces `' '` when necessary so that each line has exactly `maxWidth` characters.

Extra spaces between words should be distributed as evenly as possible. If the number of spaces on a line does not divide evenly between words, the empty slots on the left will be assigned more spaces than the slots on the right.

For the last line of text, it should be left-justified, and no extra space is inserted between words.

**Note:**

	- A word is defined as a character sequence consisting of non-space characters only.

	- Each word's length is guaranteed to be greater than `0` and not exceed `maxWidth`.

	- The input array `words` contains at least one word.

 

**Example 1:**

```
Input: words = ["This", "is", "an", "example", "of", "text", "justification."], maxWidth = 16
Output:
[
   "This    is    an",
   "example  of text",
   "justification.  "
]
```

**Example 2:**

```
Input: words = ["What","must","be","acknowledgment","shall","be"], maxWidth = 16
Output:
[
  "What   must   be",
  "acknowledgment  ",
  "shall be        "
]
Explanation: Note that the last line is "shall be    " instead of "shall     be", because the last line must be left-justified instead of fully-justified.
Note that the second line is also left-justified because it contains only one word.
```

**Example 3:**

```
Input: words = ["Science","is","what","we","understand","well","enough","to","explain","to","a","computer.","Art","is","everything","else","we","do"], maxWidth = 20
Output:
[
  "Science  is  what we",
  "understand      well",
  "enough to explain to",
  "a  computer.  Art is",
  "everything  else  we",
  "do                  "
]
```

 

**Constraints:**

	- `1 <= words.length <= 300`

	- `1 <= words[i].length <= 20`

	- `words[i]` consists of only English letters and symbols.

	- `1 <= maxWidth <= 100`

	- `words[i].length <= maxWidth`

---

## Brute Force

Try every possible split of words into lines and every distribution of spaces, which is exponential time O(2^n)

## Intuition

**Greedy** works because we always want to fill a line as much as possible; any unused capacity would only increase spaces on later lines. Once a line's words are fixed, the **even distribution** of the remaining blanks is deterministic, so we can compute the line in O(1).

## Optimal Approach

Use a **greedy** scan to collect words for the current line, then build the line with **even space distribution**; the last line and single‑word lines are handled specially.

## Step-by-Step Algorithm

1. Initialize an index i = 0 and an empty result list.
2. While i < len(words): collect words from i onward while the total length plus at least one space between each does not exceed maxWidth; let count be number of words and line_len the sum of their lengths.
3. If this is the last line or count == 1, left‑justify: join words with a single space and pad the end with spaces to reach maxWidth.
4. Otherwise compute total_spaces = maxWidth - line_len; each gap gets base = total_spaces // (count-1) spaces and the first extra = total_spaces % (count-1) gaps receive one additional space; build the line by concatenating word + appropriate spaces.
5. Append the constructed line to result and set i to the next word index.

## Dry Run

- words=["This","is","an","example","of","text","justification."], maxWidth=16
- i=0 → collect "This","is","an" (len=4+2+2 +2 spaces=10) next word "example" would exceed, so line words=3
- Not last line, gaps=2, total_spaces=16- (4+2+2)=8, base=4, extra=0 → line="This"+4sp+"is"+4sp+"an"

---

## Code

```python
class Solution:
    def fullJustify(self, words, maxWidth):
        res = []
        i = 0
        n = len(words)
        while i < n:
            # collect words for the current line
            line_len = len(words[i])
            j = i + 1
            while j < n and line_len + 1 + len(words[j]) <= maxWidth:
                line_len += 1 + len(words[j])  # 1 for the space before the word
                j += 1
            count = j - i
            # last line or single word line
            if j == n or count == 1:
                line = ' '.join(words[i:j])
                line += ' ' * (maxWidth - len(line))
            else:
                total_spaces = maxWidth - sum(len(w) for w in words[i:j])
                gaps = count - 1
                base = total_spaces // gaps
                extra = total_spaces % gaps
                line_parts = []
                for k in range(gaps):
                    line_parts.append(words[i + k])
                    spaces = base + (1 if k < extra else 0)
                    line_parts.append(' ' * spaces)
                line_parts.append(words[j - 1])
                line = ''.join(line_parts)
            res.append(line)
            i = j
        return res
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each word is visited once while building lines |
| **Space** | `O(n)` | Result stores all characters of the output, extra variables are O(1) |

## Edge Cases

- A line with a single word (needs left‑justification)
- The last line (always left‑justified)
- maxWidth equal to the length of a single word
- All words fit in one line

---

## Interview Tips

- Clarify the definition of a "gap" and how extra spaces are assigned to the leftmost gaps
- Mention handling of the last line and single‑word lines early to avoid bugs
- Explain why greedy packing is optimal before coding
- State the time and space complexities explicitly

## Follow-up Questions

- How would you modify the solution to support hyphenation of words?
- Can you output the justified text in a streaming fashion without storing all lines?
- What if the input contains Unicode characters with varying display widths?

## Key Takeaways

- **Greedy** line filling works when the objective is to minimize leftover space per line
- **Even space distribution** can be computed with integer division and remainder
- Handle **edge cases** (last line, single word) separately

## Related Problems

- 68. Text Justification
- 159. Longest Substring with At Most Two Distinct Characters
- 151. Reverse Words in a String
- 43. Multiply Strings

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
