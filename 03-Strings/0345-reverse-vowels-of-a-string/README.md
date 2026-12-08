# 345. Reverse Vowels of a String

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/reverse-vowels-of-a-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s`, reverse only all the vowels in the string and return it.

The vowels are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`, and they can appear in both lower and upper cases, more than once.

 

**Example 1:**

**Input:** s = "IceCreAm"

**Output:** "AceCreIm"

**Explanation:**

The vowels in `s` are `['I', 'e', 'e', 'A']`. On reversing the vowels, s becomes `"AceCreIm"`.

**Example 2:**

**Input:** s = "leetcode"

**Output:** "leotcede"

 

**Constraints:**

	- `1 <= s.length <= 3 * 10^5`

	- `s` consist of **printable ASCII** characters.

---

## Brute Force

Scan the string, collect all vowels, reverse the list, then rebuild the string by replacing each vowel with the next from the reversed list; O(n) time but O(n) extra space for the vowel list and rebuilt string.

## Intuition

The **vowel positions** are the only places that need to change, and swapping the first vowel with the last, the second with the second‑last, etc., achieves the reversal in a single pass. By moving two pointers from both ends we can perform these swaps in‑place without extra storage for the whole string.

## Optimal Approach

Use the **two‑pointer** technique on the character array, advancing the left pointer until it hits a vowel and the right pointer until it hits a vowel, then swap them.

## Step-by-Step Algorithm

1. Convert the input string to a list of characters for O(1) index assignment.
2. Initialize **left** at 0 and **right** at len(s)-1.
3. While **left** < **right**, move **left** forward until s[left] is a vowel or left >= right; similarly move **right** backward until s[right] is a vowel or left >= right.
4. Swap s[left] and s[right], then increment **left** and decrement **right**.
5. After the loop, join the list back into a string and return it.

## Dry Run

- s = "IceCreAm" → list = ['I','c','e','C','r','e','A','m']
- left=0 (I vowel), right=7 (m not vowel) → right moves to 6 (A vowel)
- swap positions 0 and 6 → ['A','c','e','C','r','e','I','m']
- left=1 (c not vowel) → left moves to 2 (e vowel); right=5 (e vowel)
- swap positions 2 and 5 → ['A','c','e','C','r','e','I','m'] (same letters, no change)
- left=3, right=4 → both non‑vowels, pointers cross → stop. Result "AceCreIm"

---

## Code

```python
class Solution:
    def reverseVowels(self, s: str) -> str:
        # Set of vowels for O(1) membership test (both cases)
        vowels = set('aeiouAEIOU')
        # Convert to list for mutable swaps
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            # Move left forward to next vowel
            while left < right and chars[left] not in vowels:
                left += 1
            # Move right backward to previous vowel
            while left < right and chars[right] not in vowels:
                right -= 1
            if left < right:
                # Swap the vowels
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return ''.join(chars)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited at most once by the two pointers. |
| **Space** | `O(1)` | The algorithm modifies the character list in place and uses only a few extra variables. |

## Edge Cases

- String with no vowels (e.g., "bcdfg") – should return unchanged string.
- All characters are vowels – the string is fully reversed.
- Single character string – returns itself.
- Mixed case vowels – both upper and lower case are treated equally.

---

## Interview Tips

- Clarify that vowels are case‑insensitive and list them explicitly.
- Mention converting to a list to allow O(1) swaps, then converting back to a string.
- Discuss why two pointers give O(1) extra space compared to storing all vowels.
- Explain how the algorithm handles non‑alphabetic printable ASCII characters – they are simply ignored.

## Follow-up Questions

- Can you modify the solution to work with Unicode characters?
- What if we need to reverse only consonants instead of vowels?
- How would you adapt the algorithm to work in a streaming context where the string is too large to fit in memory?

## Key Takeaways

- **Two‑pointer** scanning is ideal for problems that require reversing or pairing elements from both ends.
- In‑place swapping on a mutable array avoids extra **O(n)** space.
- Treat character classification (vowel vs. non‑vowel) as a constant‑time lookup, typically via a **set**.

## Related Problems

- Reverse String
- Sort Characters By Frequency
- Valid Palindrome
- Rearrange String k Distance Apart

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
