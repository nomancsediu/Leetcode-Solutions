# 424. Longest Repeating Character Replacement

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window |
| **LeetCode** | [Open problem](https://leetcode.com/problems/longest-repeating-character-replacement/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given a string `s` and an integer `k`. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most `k` times.

Return the length of the longest substring containing the same letter you can get after performing the above operations.

 

**Example 1:**

```
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
```

**Example 2:**

```
Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.
```

 

**Constraints:**

	- `1 <= s.length <= 10^5`

	- `s` consists of only uppercase English letters.

	- `0 <= k <= s.length`

---

## Brute Force

Check every possible substring, count frequencies and see if it can be turned into all same letters with ≤k changes; O(n^2) time

## Intuition

The longest valid window is one where the number of letters that need to be changed (window size minus the count of the most frequent letter) does not exceed k. **Expanding** the window keeps this condition true, and when it breaks we **shrink** from the left. The max window size seen is the answer.

## Optimal Approach

Use a **sliding window** with a frequency array (size 26) to track counts of characters in the current window and maintain the count of the **most frequent** character.

## Step-by-Step Algorithm

1. Initialize left pointer = 0, max_len = 0, max_count = 0 and an array freq[26] = 0.
2. Iterate right pointer from 0 to n‑1, increment freq[s[right]] and update max_count = max(max_count, freq[s[right]]).
3. While (window length – max_count) > k, decrement freq[s[left]] and move left forward.
4. Update max_len = max(max_len, window length) after each right expansion.

## Dry Run

- s="AABABBA", k=1
- right=0, char A → freq[A]=1, max_count=1, window=1, (1-1)<=1 → max_len=1
- right=1, char A → freq[A]=2, max_count=2, window=2, (2-2)<=1 → max_len=2
- right=2, char B → freq[B]=1, max_count=2, window=3, (3-2)=1≤1 → max_len=3
- right=3, char A → freq[A]=3, max_count=3, window=4, (4-3)=1≤1 → max_len=4
- right=4, char B → freq[B]=2, max_count=3, window=5, (5-3)=2>1 → shrink left: left char A, freq[A]=2, left=1, window=4, (4-3)=1≤1 → max_len stays 4

---

## Code

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0] * 26  # frequency of each uppercase letter in current window
        left = 0
        max_count = 0  # count of most frequent char in window
        max_len = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - ord('A')
            freq[idx] += 1
            # update the max frequency seen so far in this window
            if freq[idx] > max_count:
                max_count = freq[idx]
            # if changes needed exceed k, shrink from left
            while (right - left + 1) - max_count > k:
                freq[ord(s[left]) - ord('A')] -= 1
                left += 1
                # note: max_count may be stale but does not affect correctness
            # update answer
            current_len = right - left + 1
            if current_len > max_len:
                max_len = current_len
        return max_len
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited at most twice (once by right, once by left). |
| **Space** | `O(1)` | Frequency array size is fixed (26). |

## Edge Cases

- k equals 0 (no changes allowed)
- All characters already the same
- String length 1
- k equals string length

---

## Interview Tips

- Explain why (window‑size – max_count) represents needed changes
- Clarify that max_count can be kept lazily because it never decreases the answer
- Mention handling of uppercase only simplifies to size‑26 array
- State that the algorithm works in linear time even for 10^5 length

## Follow-up Questions

- Can you adapt the solution for lowercase or Unicode characters?
- What if you need to return the actual substring, not just its length?
- How would you modify it to allow at most k distinct characters in the window?

## Key Takeaways

- **Sliding window** is ideal for longest subarray/substr with a constraint
- Maintain **aggregate info** (max frequency) to check feasibility in O(1)
- When the condition breaks, **shrink** the window from the left

## Related Problems

- 424. Longest Repeating Character Replacement
- 3. Longest Substring Without Repeating Characters
- 76. Minimum Window Substring
- 567. Permutation in String

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
