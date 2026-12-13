# 3. Longest Substring Without Repeating Characters

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window with Hash Map |
| **LeetCode** | [Open problem](https://leetcode.com/problems/longest-substring-without-repeating-characters/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s`, find the length of the **longest** **substring** without duplicate characters.

 

**Example 1:**

```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
```

**Example 2:**

```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
```

**Example 3:**

```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
```

 

**Constraints:**

	- `0 <= s.length <= 10^5`

	- `s` consists of English letters, digits, symbols and spaces.

---

## Brute Force

Check every possible substring and verify uniqueness, which is O(n^3) in the worst case.

## Intuition

The **sliding window** maintains a contiguous segment that contains no duplicates; when a repeat appears we slide the left bound past the previous occurrence, guaranteeing each character is processed at most twice.

## Optimal Approach

Use a **hash map** (or array) to store the latest index of each character and two pointers (left and right) to define the current window.

## Step-by-Step Algorithm

1. Initialize a hash map to record the last index of each character and set left = 0, max_len = 0.
2. Iterate right from 0 to len(s)-1:
3. If s[right] is in the map and its stored index >= left, move left to map[s[right]] + 1.
4. Update the map with the current index of s[right].
5. Compute max_len = max(max_len, right - left + 1).

## Dry Run

- s = "abca"
- right=0, char='a', not in map -> map{'a':0}, max_len=1
- right=1, char='b', not in map -> map{'b':1}, max_len=2
- right=2, char='c', not in map -> map{'c':2}, max_len=3
- right=3, char='a', map['a']=0 >= left(0) -> left=0+1=1, update map{'a':3}, window='bca', length=3, max_len stays 3

---

## Code

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_index = {}
        left = 0
        max_len = 0
        for right, ch in enumerate(s):
            if ch in last_index and last_index[ch] >= left:
                left = last_index[ch] + 1  # slide window past previous occurrence
            last_index[ch] = right
            max_len = max(max_len, right - left + 1)
        return max_len
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited at most twice, once by right and once by left. |
| **Space** | `O(min(n, m))` | The hash map stores at most one entry per distinct character (m is the character set size). |

## Edge Cases

- Empty string returns 0
- All identical characters, e.g., "aaaa" returns 1
- String with all unique characters returns its length

---

## Interview Tips

- Clarify that the substring must be contiguous, not a subsequence.
- Explain why moving left only forward preserves O(n) time.
- Mention alternative using an array of size 128/256 for ASCII to improve constant factor.

## Follow-up Questions

- How would you modify the solution to return the substring itself?
- Can you handle Unicode characters efficiently?

## Key Takeaways

- **Sliding window** is ideal for longest/shortest subarray/substring with a constraint.
- Use a **hash map** to remember positions of elements for O(1) look‑ups.
- When a violation occurs, move the left pointer just past the previous occurrence.

## Related Problems

- Longest Substring with At Most K Distinct Characters
- Minimum Window Substring
- Permutation in String
- Longest Subarray with Sum at Most K

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
