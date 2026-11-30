# 344. Reverse String

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/reverse-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Write a function that reverses a string. The input string is given as an array of characters `s`.

You must do this by modifying the input array in-place with `O(1)` extra memory.

 

**Example 1:**

```
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
```
**Example 2:**

```
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
```

 

**Constraints:**

	- `1 <= s.length <= 10^5`

	- `s[i]` is a printable ascii character.

---

## Brute Force

Swap each character with every other character using nested loops, which leads to O(n^2) time.

## Intuition

By using **two pointers**—one at the start and one at the end—we can swap the outermost characters and then move inward, guaranteeing each element is touched only once, which yields linear time.

## Optimal Approach

Use the **two‑pointer** technique to reverse the array in‑place, swapping s[left] and s[right] while moving the pointers toward each other.

## Step-by-Step Algorithm

1. Initialize left = 0 and right = len(s) - 1.
2. While left < right, swap s[left] and s[right].
3. Increment left and decrement right after each swap.
4. Continue until left >= right, at which point the array is reversed.

## Dry Run

- Start: s=["h","e","l","l","o"], left=0, right=4
- Swap s[0] and s[4] → ["o","e","l","l","h"], left=1, right=3
- Swap s[1] and s[3] → ["o","l","l","e","h"], left=2, right=2
- Stop because left == right; final array is reversed.

---

## Code

```python
class Solution:
    def reverseString(self, s: list[str]) -> None:
        """Reverses the list of characters in-place.
        Do not return anything, modify s directly.
        """
        left, right = 0, len(s) - 1
        while left < right:
            # swap the characters at left and right
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited at most once during the swaps. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Single‑character array","Even length array","Array containing spaces or special characters

---

## Interview Tips

- State that you will use two pointers moving from both ends.
- Mention that swapping is done in‑place, so no extra list is needed.
- Clarify that the algorithm works for any printable ASCII character, not just letters.

## Follow-up Questions

- Can you reverse a substring of the array?
- How would you handle Unicode characters that may be represented by multiple code units?
- What if the input were a linked list instead of an array?

## Key Takeaways

- **Two Pointers** is ideal for problems that require symmetric processing from both ends.
- In‑place reversal achieves **O(1)** extra space.
- Swapping elements while moving pointers guarantees **O(n)** time.

## Related Problems

- Reverse Integer
- String to Integer (atoi)
- Valid Palindrome
- Rotate Array

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
