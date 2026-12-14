# 567. Permutation in String

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window with Fixed-size Frequency Map |
| **LeetCode** | [Open problem](https://leetcode.com/problems/permutation-in-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two strings `s1` and `s2`, return `true` if `s2` contains a permutation of `s1`, or `false` otherwise.

In other words, return `true` if one of `s1`'s permutations is the substring of `s2`.

 

**Example 1:**

```
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```

**Example 2:**

```
Input: s1 = "ab", s2 = "eidboaoo"
Output: false
```

 

**Constraints:**

	- `1 <= s1.length, s2.length <= 10^4`

	- `s1` and `s2` consist of lowercase English letters.

---

## Brute Force

Check every substring of length len(s1) in s2 and compare sorted strings or frequency counts; O(n*m) time where n=len(s2), m=len(s1).

## Intuition

Because we only need to know whether any window of size |s1| has the same character multiset as s1, we can maintain a **frequency difference counter** while sliding the window. When the counter is all zeros the current window is a permutation.

## Optimal Approach

Use a **sliding window** of length len(s1) together with an **array of size 26** to store the difference between required and current character counts.

## Step-by-Step Algorithm

1. **Initialize** an array diff[26] with counts of s1 (increment) and the first window of s2 (decrement).
2. **Count** how many entries in diff are zero; store as matches.
3. Slide the window one step right: **remove** left char (increment its diff) and **add** right char (decrement its diff), updating matches accordingly.
4. If matches equals 26 at any position, return true; after the loop return false.

## Dry Run

- s1='ab', s2='eidbaooo', len=2
- diff after init: a:+1,b:+1, e:-1,i:-1,d:-1 (others 0) → matches=22
- Slide to window 'ei': update e,i counts, matches stays 22
- ... after sliding to window 'ba': diff becomes all zeros → matches=26 → return true

---

## Code

```python
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        if n > m:
            return False
        # diff[i] = count in s1 - count in current window of s2
        diff = [0] * 26
        for ch in s1:
            diff[ord(ch) - ord('a')] += 1
        for i in range(n):
            diff[ord(s2[i]) - ord('a')] -= 1
        # number of positions where diff == 0
        matches = sum(1 for x in diff if x == 0)
        if matches == 26:
            return True
        for i in range(n, m):
            left = ord(s2[i - n]) - ord('a')
            right = ord(s2[i]) - ord('a')
            # add left char back (increment diff)
            if diff[left] == 0:
                matches -= 1
            diff[left] += 1
            if diff[left] == 0:
                matches += 1
            # remove right char (decrement diff)
            if diff[right] == 0:
                matches -= 1
            diff[right] -= 1
            if diff[right] == 0:
                matches += 1
            if matches == 26:
                return True
        return False
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is processed a constant number of times while the window slides. |
| **Space** | `O(1)` | Frequency array size is fixed (26). |

## Edge Cases

- s1 longer than s2 → false
- Both strings identical
- All characters same, e.g., s1='aaa', s2='aaaaa'

---

## Interview Tips

- Mention early that only lowercase letters allow a fixed-size array instead of a hashmap.
- Explain how you track the number of matched counts to avoid O(26) check each slide.
- Clarify handling of the first window separately before the loop.

## Follow-up Questions

- How would you adapt the solution for Unicode characters?
- Can you solve it using only a hashmap without the matches counter?

## Key Takeaways

- **Sliding window** works well when the window size is fixed.
- Maintain a **difference counter** to compare multisets efficiently.
- Use a **matches variable** to achieve O(1) window validation.

## Related Problems

- Find All Anagrams in a String
- Longest Substring Without Repeating Characters
- Minimum Window Substring

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
