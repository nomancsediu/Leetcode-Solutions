# 409. Longest Palindrome

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Hash Map counting |
| **LeetCode** | [Open problem](https://leetcode.com/problems/longest-palindrome/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s` which consists of lowercase or uppercase letters, return the length of the **longest palindrome** that can be built with those letters.

Letters are **case sensitive**, for example, `"Aa"` is not considered a palindrome.

 

**Example 1:**

```
Input: s = "abccccdd"
Output: 7
Explanation: One longest palindrome that can be built is "dccaccd", whose length is 7.
```

**Example 2:**

```
Input: s = "a"
Output: 1
Explanation: The longest palindrome that can be built is "a", whose length is 1.
```

 

**Constraints:**

	- `1 <= s.length <= 2000`

	- `s` consists of lowercase **and/or** uppercase English letters only.

---

## Brute Force

Count all subsets of characters and check each permutation for palindrome, which is exponential O(2^n * n!).

## Intuition

A palindrome can use pairs of identical characters on both sides; any character with an even count contributes fully, while at most one odd‑count character can sit in the center. **Counting frequencies** lets us compute the maximal length directly.

## Optimal Approach

Use a **hash map** (or array of size 52) to count each character, then sum the largest even contributions and add one if any odd count exists.

## Step-by-Step Algorithm

1. **Count** occurrences of each character using a dictionary.
2. **Initialize** result = 0 and a flag has_odd = False.
3. Iterate over the counts: add count // 2 * 2 to result; if count is odd set has_odd = True.
4. After the loop, if has_odd is True add 1 to result for the central character.
5. Return result.

## Dry Run

- s = "abccccdd"
- Counts: a:1, b:1, c:4, d:2
- result starts 0, has_odd False
- a -> add 0, has_odd True
- b -> add 0, has_odd stays True
- c -> add 4, result=4
- d -> add 2, result=6
- has_odd is True so result+=1 => 7

---

## Code

```python
class Solution:
    def longestPalindrome(self, s: str) -> int:
        # Count frequency of each character
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        length = 0
        odd_found = False
        for cnt in freq.values():
            # Add the largest even number <= cnt
            length += (cnt // 2) * 2
            if cnt % 2 == 1:
                odd_found = True
        # If any odd count exists, we can place one character in the center
        if odd_found:
            length += 1
        return length
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | We scan the string once and then iterate over at most 52 distinct characters. |
| **Space** | `O(1)` | The frequency map size is bounded by the alphabet size (52). |

## Edge Cases

- Single character string
- All characters have odd counts
- All characters have even counts
- Mixed case sensitivity, e.g., "Aa"

---

## Interview Tips

- Clarify that uppercase and lowercase are distinct before counting.
- Mention that you can use an array of length 128 for simplicity.
- Explain why only one odd count can be placed in the middle.
- Discuss how the solution scales to Unicode if needed.

## Follow-up Questions

- How would you modify the solution to actually construct one longest palindrome string?
- Can you solve it without extra space using bit manipulation?

## Key Takeaways

- **Frequency counting** is often enough for palindrome length problems.
- **Even/odd** split determines contribution to the answer.
- When only one odd element can be used, a simple flag suffices.

## Related Problems

- 409. Longest Palindrome
- 383. Ransom Note
- 242. Valid Anagram
- 151. Reverse Words in a String

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
