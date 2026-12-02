# 680. Valid Palindrome II

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/valid-palindrome-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s`, return `true` if the `s` can be palindrome after deleting **at most one** character from it.

 

**Example 1:**

```
Input: s = "aba"
Output: true
```

**Example 2:**

```
Input: s = "abca"
Output: true
Explanation: You could delete the character 'c'.
```

**Example 3:**

```
Input: s = "abc"
Output: false
```

 

**Constraints:**

	- `1 <= s.length <= 10^5`

	- `s` consists of lowercase English letters.

---

## Brute Force

Check every possible deletion by removing each character and testing if the resulting string is a palindrome; O(n^2) time because each check is O(n).

## Intuition

A palindrome reads the same forward and backward, so mismatched characters can only be fixed by removing one of them. **If we encounter the first mismatch, we only need to verify one of the two possible deletions**, because any later mismatch would already make it impossible.

## Optimal Approach

Use the **two‑pointer** technique: start pointers at both ends and move inward. When a mismatch occurs, try skipping the left character or the right character and check if the remaining substring is a palindrome.

## Step-by-Step Algorithm

1. Initialize left=0 and right=len(s)-1.
2. While left<right, compare s[left] and s[right].
3. If they match, increment left and decrement right.
4. If they mismatch, return true if either the substring s[left+1:right+1] or s[left:right] is a palindrome (helper function).
5. If the loop finishes, the string is already a palindrome, return true.

## Dry Run

- s="abca"
- left=0('a'), right=3('a') → match → left=1, right=2
- left=1('b'), right=2('c') → mismatch
- Check s[2:3]="c" (skip left) → palindrome → return true

---

## Code

```python
class Solution:
    def validPalindrome(self, s: str) -> bool:
        # helper to check if substring s[l:r+1] is a palindrome
        def is_pal(l: int, r: int) -> bool:
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        left, right = 0, len(s) - 1
        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                # try skipping left or right character
                return is_pal(left + 1, right) or is_pal(left, right - 1)
        return True
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is examined at most twice, once in the main scan and once in the optional helper check. |
| **Space** | `O(1)` | Only a few integer indices are stored; no extra data structures proportional to input size. |

## Edge Cases

- Single character string
- All characters identical
- Mismatch at the very ends
- String requiring deletion of the first or last character

---

## Interview Tips

- State the palindrome property and why only one deletion matters.
- Explain the helper function runs in O(n) but is called at most once, keeping overall linear time.
- Mention handling of edge cases like empty or single‑character strings.
- If asked, discuss how to extend to "delete at most k characters" using recursion or DP.

## Follow-up Questions

- How would you modify the solution to allow deleting up to k characters?
- Can you solve it without a helper function, using only the two pointers?
- What is the runtime if the input is a Unicode string with multi‑byte characters?

## Key Takeaways

- **Two‑pointer** scanning is ideal for palindrome‑type problems.
- When a single deviation is allowed, **branch once** at the first conflict and verify the two possibilities.
- Keep helper checks **O(1)** extra space to maintain overall constant space.

## Related Problems

- Valid Palindrome
- Longest Palindromic Substring
- Palindrome Partitioning II
- Valid Anagram

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
