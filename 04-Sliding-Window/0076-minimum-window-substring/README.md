# 76. Minimum Window Substring

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window with Hash Map |
| **LeetCode** | [Open problem](https://leetcode.com/problems/minimum-window-substring/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two strings `s` and `t` of lengths `m` and `n` respectively, return the **minimum window** **substring** of `s` such that every character in `t` (**including duplicates**) is included in the window. If there is no such substring, return the empty string `""`.

The testcases will be generated such that the answer is **unique**.

 

**Example 1:**

```
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
```

**Example 2:**

```
Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
```

**Example 3:**

```
Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
```

 

**Constraints:**

	- `m == s.length`

	- `n == t.length`

	- `1 <= m, n <= 10^5`

	- `s` and `t` consist of uppercase and lowercase English letters.

 

**Follow up:** Could you find an algorithm that runs in `O(m + n)` time?

---

## Brute Force

Check every possible substring of s and verify it contains all chars of t, O(m^2 * n) time.

## Intuition

We expand a right pointer until the window covers all required characters, then shrink from the left to discard unnecessary chars, keeping the smallest valid window. **Counting** needed characters lets us know when the window is valid, and the **two‑pointer** movement guarantees linear time.

## Optimal Approach

Use a **sliding window** (two pointers) together with a **hash map** (Counter) to track character frequencies required and currently satisfied.

## Step-by-Step Algorithm

1. Create a Counter for t storing required frequencies.
2. Initialize left = 0, formed = 0, and a Counter for the current window.
3. Move right pointer over s, updating the window Counter; when a character's count matches the required count, increment formed.
4. When formed equals the number of unique chars needed, try to shrink the window from the left while still valid, updating the best answer.
5. Continue until right reaches the end of s, then return the best substring or "".

## Dry Run

- s='ADOBECODEBANC', t='ABC' -> need={'A':1,'B':1,'C':1}, required=3
- right=0 'A': window{'A':1} -> formed=1
- right=1 'D': no change
- right=2 'O': no change
- right=3 'B': window{'B':1} -> formed=2
- right=4 'E': no change
- right=5 'C': window{'C':1} -> formed=3 (valid) -> shrink left to 1, window='ADOBEC' length6
- continue moving right, eventually find minimal window 'BANC' length4.

---

## Code

```python
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        from collections import Counter
        if not s or not t:
            return ""
        need = Counter(t)
        required = len(need)
        left = 0
        formed = 0
        window_counts = {}
        ans = (float('inf'), None, None)  # length, left, right
        for right, ch in enumerate(s):
            window_counts[ch] = window_counts.get(ch, 0) + 1
            if ch in need and window_counts[ch] == need[ch]:
                formed += 1
            while left <= right and formed == required:
                if right - left + 1 < ans[0]:
                    ans = (right - left + 1, left, right)
                left_char = s[left]
                window_counts[left_char] -= 1
                if left_char in need and window_counts[left_char] < need[left_char]:
                    formed -= 1
                left += 1
        if ans[0] == float('inf'):
            return ""
        return s[ans[1]: ans[2] + 1]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(m + n)` | Each character is visited at most twice, once by right and once by left. |
| **Space** | `O(1)` | Hash maps store at most the 52 possible letters, independent of input size. |

## Edge Cases

- t longer than s
- t contains characters not present in s
- s and t consist of a single repeated character
- All characters of t are already in the first window

---

## Interview Tips

- Clarify that the answer is unique, so you can return the first minimal window you find.
- Mention handling of uppercase vs lowercase as distinct characters.
- Explain why we track 'formed' instead of comparing whole counters each time.

## Follow-up Questions

- Can you modify the solution to return all minimum windows?
- How would you adapt it for Unicode characters?
- What if the input strings are streamed and you cannot store the whole s?

## Key Takeaways

- **Sliding window** is ideal for substring problems with a containment condition.
- Use a **frequency map** to know when the window satisfies the requirement.
- Maintain a **formed** counter to avoid O(Alphabet) checks each step.

## Related Problems

- Longest Substring Without Repeating Characters
- Permutation in String
- Find All Anagrams in a String
- Substring with Concatenation of All Words

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
