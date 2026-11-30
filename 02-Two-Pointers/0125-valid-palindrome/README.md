# 125. Valid Palindrome

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/valid-palindrome/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` if it is a **palindrome**, or `false` otherwise.

 

**Example 1:**

```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
```

**Example 2:**

```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
```

**Example 3:**

```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.
```

 

**Constraints:**

	- `1 <= s.length <= 2 * 10^5`

	- `s` consists only of printable ASCII characters.

---

## Brute Force

Check every character by building a cleaned string then compare it to its reverse, which costs O(n) time and O(n) extra space.

## Intuition

After normalizing the string, the palindrome property can be verified by **comparing symmetric characters** from both ends. If any mismatch occurs, it cannot be a palindrome; otherwise it is. Using two pointers lets us do this in a single pass without extra storage.

## Optimal Approach

Use the **Two Pointers** technique: one pointer starts at the beginning, the other at the end, and both move towards the centre while skipping non‑alphanumeric characters and comparing lower‑cased letters.

## Step-by-Step Algorithm

1. Initialize left = 0 and right = len(s) - 1.
2. While left < right, advance left until s[left] is alphanumeric or left >= right.
3. Similarly, move right backward until s[right] is alphanumeric or left >= right.
4. Compare lowercased s[left] and s[right]; if they differ, return False.
5. If they match, increment left and decrement right and repeat.
6. If the loop finishes, return True.

## Dry Run

- s = "A man, a plan, a canal: Panama"
- left=0('A'), right=29('a') -> compare 'a'=='a' ok
- left moves to 2('m'), right moves to 27('m') -> compare ok
- continue until pointers cross, all matches -> return True

---

## Code

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            # Move left to next alphanumeric character
            while left < right and not s[left].isalnum():
                left += 1
            # Move right to previous alphanumeric character
            while left < right and not s[right].isalnum():
                right -= 1
            if left < right:
                if s[left].lower() != s[right].lower():
                    return False
                left += 1
                right -= 1
        return True
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is examined at most once. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- String containing only spaces or punctuation
- Single character string
- All characters are non‑alphanumeric
- Mixed case letters

---

## Interview Tips

- Clarify handling of non‑alphanumeric characters and case conversion early.
- Mention that Python's str.isalnum() handles letters and digits.
- Explain why two pointers give O(1) extra space compared to building a new string.
- State the early‑exit condition when a mismatch is found.

## Follow-up Questions

- Can you solve it without using built‑in functions like isalnum()?
- How would you modify the solution to return the longest palindromic substring?
- What if the input size is huge and you need to process it as a stream?

## Key Takeaways

- **Two Pointers** are ideal for symmetric checks on arrays or strings.
- Skipping irrelevant characters while moving pointers keeps the algorithm **O(n)** time and **O(1)** space.
- Normalizing input (case, filtering) can often be done on‑the‑fly to avoid extra memory.

## Related Problems

- Valid Palindrome II
- Longest Palindromic Substring
- Palindrome Partitioning
- String to Integer (atoi)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
