# 387. First Unique Character in a String

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Hash Map counting |
| **LeetCode** | [Open problem](https://leetcode.com/problems/first-unique-character-in-a-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s`, find the **first** non-repeating character in it and return its index. If it **does not** exist, return `-1`.

 

**Example 1:**

**Input:** s = "leetcode"

**Output:** 0

**Explanation:**

The character `'l'` at index 0 is the first character that does not occur at any other index.

**Example 2:**

**Input:** s = "loveleetcode"

**Output:** 2

**Example 3:**

**Input:** s = "aabb"

**Output:** -1

 

**Constraints:**

	- `1 <= s.length <= 10^5`

	- `s` consists of only lowercase English letters.

---

## Brute Force

Iterate each character and for each scan the whole string to count occurrences, giving O(n^2) time.

## Intuition

The **first unique** character is the one whose frequency is exactly one and appears earliest. By counting frequencies once we can later locate the earliest index with count 1 in a single pass.

## Optimal Approach

Use a **hash map** (or an array of size 26) to store the frequency of each character, then scan the string again to find the first index whose character has frequency 1.

## Step-by-Step Algorithm

1. Initialize an array freq[26] to 0.
2. Iterate over s and increment freq[ord(ch)-ord('a')] for each character.
3. Iterate over s with index i; for each character check if its frequency is 1.
4. Return i at the first such occurrence; if none found, return -1.

## Dry Run

- s = "loveleetcode"
- freq after first pass: l:2, o:2, v:1, e:4, t:1, c:1, d:1

---

## Code

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        # frequency array for 26 lowercase letters
        freq = [0] * 26
        a_ord = ord('a')
        for ch in s:
            freq[ord(ch) - a_ord] += 1
        # second pass to find first unique character
        for i, ch in enumerate(s):
            if freq[ord(ch) - a_ord] == 1:
                return i
        return -1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | We traverse the string twice, each O(n). |
| **Space** | `O(1)` | Frequency array size is fixed (26). |

## Edge Cases

- All characters repeat (e.g., "aabb")
- String length 1
- String with only one unique character at the end

---

## Interview Tips

- Clarify that the string contains only lowercase letters, allowing a fixed‑size array.
- Mention trade‑offs between using a dict vs. an array for frequency counts.
- Explain early exit if you find a unique character while scanning the second pass.

## Follow-up Questions

- Can you solve it with O(1) extra space without modifying the input?
- How would you adapt the solution for Unicode characters?
- What if you need to support updates to the string and queries for the first unique character?

## Key Takeaways

- **Frequency counting** gives O(n) time for uniqueness problems.
- A **fixed‑size array** is optimal when the alphabet size is bounded.
- Two‑pass scans are a common pattern for "first/last" criteria.

## Related Problems

- LeetCode 387: First Unique Character in a Stream
- LeetCode 242: Valid Anagram
- LeetCode 383: Ransom Note

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
