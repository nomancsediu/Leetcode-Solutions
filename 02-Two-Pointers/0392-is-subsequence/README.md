# 392. Is Subsequence

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/is-subsequence/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two strings `s` and `t`, return `true` if `s` is a **subsequence** of `t`, or `false` otherwise.

A **subsequence** of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., `"ace"` is a subsequence of `"abcde"` while `"aec"` is not).

 

**Example 1:**

```
Input: s = "abc", t = "ahbgdc"
Output: true
```
**Example 2:**

```
Input: s = "axc", t = "ahbgdc"
Output: false
```

 

**Constraints:**

	- `0 <= s.length <= 100`

	- `0 <= t.length <= 10^4`

	- `s` and `t` consist only of lowercase English letters.

 

**Follow up:** Suppose there are lots of incoming `s`, say `s1, s2, ..., sk` where `k >= 10^9`, and you want to check one by one to see if `t` has its subsequence. In this scenario, how would you change your code?

---

## Brute Force

Iterate over every character of t for each character of s, resetting the scan each time; O(|s|·|t|) time

## Intuition

We can walk through both strings **once** keeping a pointer for s and advancing it only when we see a matching character in t. If we consume all of s, it must be a subsequence. This works because the relative order is preserved by the single left‑to‑right scan.

## Optimal Approach

Use the **two‑pointer** technique: one pointer iterates t, the other tracks how many characters of s have been matched.

## Step-by-Step Algorithm

1. Initialize pointer i=0 for s and iterate j over t
2. If i < len(s) and s[i]==t[j], increment i
3. Continue scanning t until the end
4. After the loop, return i==len(s)

## Dry Run

- s='abc', t='ahbgdc'
- i=0, j=0: t[0]='a' matches s[0]='a' → i=1
- j=1: t[1]='h' no match
- j=2: t[2]='b' matches s[1]='b' → i=2
- j=3: t[3]='g' no match
- j=4: t[4]='d' no match
- j=5: t[5]='c' matches s[2]='c' → i=3
- End loop, i==len(s)=3 → true

---

## Code

```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # Edge case: empty s is always a subsequence
        if not s:
            return True
        i = 0  # pointer for s
        for ch in t:
            if i < len(s) and ch == s[i]:
                i += 1
                if i == len(s):
                    return True
        return i == len(s)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(|t|)` | Each character of t is examined at most once |
| **Space** | `O(1)` | Only a few integer variables are used |

## Edge Cases

- s is empty → always true
- t is empty but s non‑empty → false
- s and t are identical
- s longer than t → false

---

## Interview Tips

- Clarify that a subsequence preserves order but not contiguity
- Mention early‑exit when i reaches len(s) to improve runtime
- Discuss handling of empty strings explicitly
- If asked, explain why scanning t once is optimal

## Follow-up Questions

- How would you handle millions of queries s against a fixed t?
- Can you preprocess t to answer each query in O(|s|·log|t|) time?
- What if characters were Unicode or case‑insensitive?

## Key Takeaways

- **Two‑pointer** scanning is ideal for ordered‑relationship checks
- A single pass can replace nested loops when one sequence is fixed
- Preprocessing (e.g., index lists) enables fast multiple‑query checks

## Related Problems

- Longest Substring Without Repeating Characters
- Minimum Window Substring
- Word Subsets
- Find the Duplicate Number

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
