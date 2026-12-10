# 647. Palindromic Substrings

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Expand Around Center |
| **LeetCode** | [Open problem](https://leetcode.com/problems/palindromic-substrings/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s`, return the number of **palindromic substrings** in it.

A string is a **palindrome** when it reads the same backward as forward.

A **substring** is a contiguous sequence of characters within the string.

 

**Example 1:**

```
Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".
```

**Example 2:**

```
Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".
```

 

**Constraints:**

	- `1 <= s.length <= 1000`

	- `s` consists of lowercase English letters.

---

## Brute Force

Check every possible substring and test if it is a palindrome, which costs O(n^3) time because there are O(n^2) substrings and each check may take O(n).

## Intuition

A palindrome is symmetric around its middle. By **expanding** from each possible center (both single characters and gaps between characters) we can count all palindromes in linear time per center, giving O(n^2) overall.

## Optimal Approach

Use the **Expand Around Center** technique: treat each index and each gap as a potential palindrome center and expand outward while the characters match.

## Step-by-Step Algorithm

1. Iterate over each index i in the string as a center for odd‑length palindromes.
2. From i, expand left and right while s[left]==s[right]; increment a counter for each successful expansion.
3. Iterate over each gap between i and i+1 as a center for even‑length palindromes and repeat the expansion.
4. Sum the counts from both odd and even expansions and return the total.

## Dry Run

- s='aba', total=0
- Center i=0 (odd): expand (0,0) -> count+1 ("a"); stop.
- Center gap 0-1 (even): chars differ, no count.
- Center i=1 (odd): expand (1,1) -> +1 ("b"); expand (0,2) -> +1 ("aba"); stop.
- Center gap 1-2 (even): chars differ.
- Center i=2 (odd): expand (2,2) -> +1 ("a"); stop.
- Total count = 4.

---

## Code

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0
        # helper to expand around a given left and right index
        def expand(l: int, r: int) -> None:
            nonlocal count
            while l >= 0 and r < n and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
        for i in range(n):
            # odd length palindromes, center at i
            expand(i, i)
            # even length palindromes, center between i and i+1
            expand(i, i + 1)
        return count
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n^2)` | There are 2n‑1 centers and each expansion runs at most O(n) total across all centers. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Single character string
- All characters identical
- No palindrome longer than 1

---

## Interview Tips

- Mention the O(n^3) brute‑force and why it is too slow for n=1000.
- Explain why expanding from centers covers every palindrome exactly once.
- Discuss handling both odd and even length palindromes separately.

## Follow-up Questions

- Can you improve the solution to O(n) time?
- How would you modify the algorithm to return the longest palindromic substring?

## Key Takeaways

- **Expand Around Center** works for any problem that requires counting or finding palindromes.
- Treating gaps as centers handles **even‑length** palindromes.
- The technique runs in O(n^2) time with O(1) extra space.

## Related Problems

- Longest Palindromic Substring
- Valid Palindrome
- Palindrome Partitioning

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
