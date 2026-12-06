# 28. Find the Index of the First Occurrence in a String

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | String Matching (Knuth-Morris-Pratt) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two strings `needle` and `haystack`, return the index of the first occurrence of `needle` in `haystack`, or `-1` if `needle` is not part of `haystack`.

 

**Example 1:**

```
Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.
```

**Example 2:**

```
Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1.
```

 

**Constraints:**

	- `1 <= haystack.length, needle.length <= 10^4`

	- `haystack` and `needle` consist of only lowercase English characters.

---

## Brute Force

Check each possible start index in haystack and compare characters one by one; O(m·n) time where m=needle length, n=haystack length.

## Intuition

The **KMP** algorithm precomputes a longest‑prefix‑suffix (LPS) table for the needle so that when a mismatch occurs we can skip re‑examining characters that we already know match, achieving linear time.

## Optimal Approach

Use **KMP**: build the LPS array for needle, then scan haystack with two pointers that move according to the LPS values on mismatches.

## Step-by-Step Algorithm

1. Compute the LPS (longest proper prefix which is also suffix) array for needle.
2. Initialize two indices i (for haystack) and j (for needle) at 0.
3. While i < len(haystack), compare haystack[i] with needle[j].
4. If they match, increment both i and j; if j reaches len(needle), return i‑j.
5. On mismatch, if j > 0 set j = lps[j‑1]; otherwise increment i.
6. If the loop ends without a full match, return -1.

## Dry Run

- haystack='ababcab', needle='abc'
- LPS for 'abc' = [0,0,0]
- i=0,j=0: 'a'=='a' → i=1,j=1
- i=1,j=1: 'b'!='b'? actually match → i=2,j=2
- i=2,j=2: 'a'!='c' mismatch, j>0 so j=lps[1]=0
- i=2,j=0: 'a'=='a' → i=3,j=1
- i=3,j=1: 'b'=='b' → i=4,j=2
- i=4,j=2: 'c'=='c' → j=3 == len(needle) → return i‑j = 4‑3 = 1

---

## Code

```python
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Edge case: empty needle (LeetCode defines return 0)
        if not needle:
            return 0
        n, m = len(haystack), len(needle)
        if m > n:
            return -1
        # Build LPS array for needle
        lps = [0] * m
        length = 0  # length of the previous longest prefix suffix
        i = 1
        while i < m:
            if needle[i] == needle[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        # Search using KMP
        i = j = 0
        while i < n:
            if haystack[i] == needle[j]:
                i += 1
                j += 1
                if j == m:
                    return i - j  # match found
            else:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        return -1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n+m)` | Both LPS construction and the scan run in linear time. |
| **Space** | `O(m)` | Only the LPS array of size needle length is stored. |

## Edge Cases

- needle length > haystack length → return -1
- needle equals haystack → return 0
- needle is a single character
- haystack contains repeated patterns

---

## Interview Tips

- Clarify constraints and ask if built‑in functions are allowed.
- Explain the brute‑force baseline before proposing KMP.
- Walk through LPS construction to show understanding of prefix‑suffix relationships.
- Mention that KMP works for any alphabet, not just lowercase letters.

## Follow-up Questions

- How would you modify the solution to return all occurrence indices?
- Can you implement a rolling‑hash (Rabin‑Karp) version and discuss its trade‑offs?
- What if the input strings were extremely large and streamed?

## Key Takeaways

- **KMP** provides linear‑time string matching by avoiding backtracking.
- The **LPS array** captures reusable prefix information.
- Many string search problems can be solved with KMP, Z‑algorithm, or rolling hash.

## Related Problems

- Implement strStr() (LeetCode 28)
- Repeated Substring Pattern (LeetCode 459)
- Longest Prefix Suffix (LeetCode 1392)
- Rabin‑Karp Substring Search (LeetCode 187)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
