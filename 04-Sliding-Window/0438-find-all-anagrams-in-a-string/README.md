# 438. Find All Anagrams in a String

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window with Hash Map |
| **LeetCode** | [Open problem](https://leetcode.com/problems/find-all-anagrams-in-a-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two strings `s` and `p`, return an array of all the start indices of `p`'s anagrams in `s`. You may return the answer in **any order**.

 

**Example 1:**

```
Input: s = "cbaebabacd", p = "abc"
Output: [0,6]
Explanation:
The substring with start index = 0 is "cba", which is an anagram of "abc".
The substring with start index = 6 is "bac", which is an anagram of "abc".
```

**Example 2:**

```
Input: s = "abab", p = "ab"
Output: [0,1,2]
Explanation:
The substring with start index = 0 is "ab", which is an anagram of "ab".
The substring with start index = 1 is "ba", which is an anagram of "ab".
The substring with start index = 2 is "ab", which is an anagram of "ab".
```

 

**Constraints:**

	- `1 <= s.length, p.length <= 3 * 10^4`

	- `s` and `p` consist of lowercase English letters.

---

## Brute Force

Check every substring of length len(p) and compare sorted strings or frequency maps, O(n·m) time.

## Intuition

An anagram has the same character counts as p, so we can slide a fixed‑size window and maintain a **frequency counter**. When the window’s counter matches p’s counter we have an anagram.

## Optimal Approach

Use a **sliding window** of size |p| and a **hash map (array of size 26)** to track character frequencies, updating the counts as the window moves.

## Step-by-Step Algorithm

1. Build a frequency array need[26] for string p.
2. Initialize a window frequency array win[26] for the first |p| characters of s.
3. If win equals need, record index 0.
4. Slide the window one step at a time: decrement count of the outgoing char, increment count of the incoming char, and compare win with need; record the start index when they match.

## Dry Run

- s = "cbaebabacd", p = "abc"; need = [a:1,b:1,c:1].
- Initial window "cba" → win = [a:1,b:1,c:1] → match → record 0.
- Slide: remove 'c', add 'e' → win differs → no record.
- Continue sliding until window "bac" at index 6 → win matches need → record 6.

---

## Code

```python
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        # Edge case
        if len(p) > len(s):
            return []
        # Frequency arrays for 26 lowercase letters
        need = [0] * 26
        win = [0] * 26
        for ch in p:
            need[ord(ch) - ord('a')] += 1
        # Initialize the first window
        for i in range(len(p)):
            win[ord(s[i]) - ord('a')] += 1
        res = []
        if win == need:
            res.append(0)
        # Slide the window
        for i in range(len(p), len(s)):
            # add new char
            win[ord(s[i]) - ord('a')] += 1
            # remove old char
            win[ord(s[i - len(p)]) - ord('a')] -= 1
            if win == need:
                res.append(i - len(p) + 1)
        return res
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is added and removed from the window at most once. |
| **Space** | `O(1)` | Frequency arrays of fixed size 26 are used regardless of input size. |

## Edge Cases

- p longer than s → return []
- All characters identical
- s and p of length 1

---

## Interview Tips

- State the problem constraints and why a sliding window is appropriate.
- Explain how comparing two fixed‑size frequency arrays is O(1).
- Mention early exit when len(p) > len(s).

## Follow-up Questions

- How would you modify the solution for Unicode characters?
- Can you solve it using only one hash map and a counter of mismatched letters?

## Key Takeaways

- **Sliding window** works when the required substructure has a fixed size.
- Maintain **incremental state** (frequency counts) to avoid recomputing from scratch.
- Comparing two constant‑size structures is O(1).

## Related Problems

- 438. Find All Anagrams in a String
- 567. Permutation in String
-  sliding window maximum
-  Substring with Concatenation of All Words

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
