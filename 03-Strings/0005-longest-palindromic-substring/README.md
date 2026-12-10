# 5. Longest Palindromic Substring

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Expand Around Center |
| **LeetCode** | [Open problem](https://leetcode.com/problems/longest-palindromic-substring/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s`, return the longest palindromic substring in `s`.

 

**Example 1:**

```
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
```

**Example 2:**

```
Input: s = "cbbd"
Output: "bb"
```

 

**Constraints:**

	- `1 <= s.length <= 1000`

	- `s` consist of only digits and English letters.

---

## Brute Force

Check all substrings and verify palindrome, O(n^3) time because there are O(n^2) substrings and each check is O(n).

## Intuition

A palindrome mirrors around its center, so if we expand outward from every possible center we will discover all palindromes. The longest one is the answer, and this expansion is linear for each center, giving O(n^2) total.

## Optimal Approach

Use the **Expand Around Center** technique: treat each character and each gap between characters as a potential palindrome center and expand while the characters match.

## Step-by-Step Algorithm

1. Initialize start and max_len to track the best palindrome.
2. For each index i in the string, **expand** twice: once with left=i, right=i (odd length) and once with left=i, right=i+1 (even length).
3. During each expansion, move left-- and right++ while s[left]==s[right] and indices stay in bounds.
4. If the found palindrome length > max_len, update start and max_len accordingly.
5. After processing all centers, return s[start:start+max_len].

## Dry Run

- s='babad'
- i=0, odd expand: 'b' length1 → max_len=1, start=0
- i=0, even expand: '' length0 → no change
- i=1, odd expand: 'aba' length3 → update start=0, max_len=3
- i=1, even expand: '' length0
- i=2, odd expand: 'bab' length3 (equal to max, keep first)
- ... continue until end

---

## Code

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) < 2:
            return s
        start, max_len = 0, 1
        n = len(s)
        for i in range(n):
            # odd length palindrome
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > max_len:
                    start, max_len = l, r - l + 1
                l -= 1
                r += 1
            # even length palindrome
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > max_len:
                    start, max_len = l, r - l + 1
                l -= 1
                r += 1
        return s[start:start + max_len]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n^2)` | Each of the n centers expands at most n steps total. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Single character string
- All characters identical
- No palindrome longer than 1
- Even length palindrome at the very end

---

## Interview Tips

- Clarify whether you need to return any longest palindrome or the first one found.
- Mention the O(n^2) solution and then discuss Manacher's algorithm for O(n).
- Explain why expanding from both character and gap covers odd and even lengths.
- State the space usage is constant because we only store indices.

## Follow-up Questions

- Can you improve the solution to O(n) time?
- How would you modify the algorithm to count all distinct palindromic substrings?
- What if the input size could be up to 10^5, what trade‑offs would you consider?

## Key Takeaways

- **Expand Around Center** converts a global search into local expansions.
- Handling both **odd and even** centers captures all palindrome possibilities.
- When optimal linear time is required, consider **Manacher's algorithm**.

## Related Problems

- Longest Palindromic Subsequence
- Palindromic Substrings Count
- Valid Palindrome
- Shortest Palindrome

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
