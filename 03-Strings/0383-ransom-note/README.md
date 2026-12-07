# 383. Ransom Note

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Hash Map frequency count |
| **LeetCode** | [Open problem](https://leetcode.com/problems/ransom-note/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two strings `ransomNote` and `magazine`, return `true` if `ransomNote` can be constructed by using the letters from `magazine` and `false` otherwise.

Each letter in `magazine` can only be used once in `ransomNote`.

 

**Example 1:**

```
Input: ransomNote = "a", magazine = "b"
Output: false
```
**Example 2:**

```
Input: ransomNote = "aa", magazine = "ab"
Output: false
```
**Example 3:**

```
Input: ransomNote = "aa", magazine = "aab"
Output: true
```

 

**Constraints:**

	- `1 <= ransomNote.length, magazine.length <= 10^5`

	- `ransomNote` and `magazine` consist of lowercase English letters.

---

## Brute Force

Count each character in ransomNote by scanning magazine each time, leading to O(m*n) time where m and n are lengths; very inefficient for large strings.

## Intuition

We only need to know **how many times each letter appears** in both strings. If the magazine provides at least as many of each required character, the note can be built. A single pass frequency table gives this information instantly.

## Optimal Approach

Use a **hash map (array of size 26)** to store the count of each character in the magazine, then decrement while scanning the ransom note. This is a classic **frequency‑count** technique.

## Step-by-Step Algorithm

1. Initialize an array cnt[26] to zero.
2. Iterate over magazine and increment cnt[ord(ch)-ord('a')] for each character.
3. Iterate over ransomNote; for each character decrement the corresponding cnt entry; if any count becomes negative, return false.
4. If the loop finishes without a negative count, return true.

## Dry Run

- magazine = "aab" → cnt = [2,1,0,...]
- ransomNote = "aa" → first 'a': cnt[0]=1
- second 'a': cnt[0]=0 → never negative → return true

---

## Code

```python
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # frequency array for 26 lowercase letters
        cnt = [0] * 26
        for ch in magazine:
            cnt[ord(ch) - ord('a')] += 1
        for ch in ransomNote:
            idx = ord(ch) - ord('a')
            cnt[idx] -= 1
            if cnt[idx] < 0:
                return False
        return True
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n+m)` | We scan each string once. |
| **Space** | `O(1)` | The count array has fixed size 26 regardless of input size. |

## Edge Cases

- ransomNote longer than magazine
- magazine contains no needed letters
- all characters are the same
- empty strings are not allowed by constraints

---

## Interview Tips

- Clarify that letters are case‑sensitive and only lowercase as per constraints.
- Mention the trade‑off between using a dict vs a fixed‑size array for speed and space.
- Explain early exit when a count goes negative to avoid unnecessary work.

## Follow-up Questions

- Can you solve it without extra space?
- What if the strings contain Unicode characters?
- How would you handle multiple queries of ransom notes against the same magazine efficiently?

## Key Takeaways

- **Frequency counting** is ideal when you need exact multiplicities of limited‑range items.
- A fixed‑size **array as a hash map** gives O(1) access for alphabetic characters.
- Early termination on violation improves average‑case performance.

## Related Problems

- 242. Valid Anagram
- 383. Ransom Note (variant)
- 448. Find All Numbers Disappeared in an Array
- 567. Permutation in String

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
