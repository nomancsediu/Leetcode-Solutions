# 14. Longest Common Prefix

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Strings |
| **Pattern** | Horizontal Scanning |
| **LeetCode** | [Open problem](https://leetcode.com/problems/longest-common-prefix/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string `""`.

 

**Example 1:**

```
Input: strs = ["flower","flow","flight"]
Output: "fl"
```

**Example 2:**

```
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
```

 

**Constraints:**

	- `1 <= strs.length <= 200`

	- `0 <= strs[i].length <= 200`

	- `strs[i]` consists of only lowercase English letters if it is non-empty.

---

## Brute Force

Compare each string with every other character position; O(n*m) where n is number of strings and m is average length, checking each character repeatedly.

## Intuition

The common prefix can be found by **reducing** the candidate prefix as soon as a mismatch is discovered. By scanning strings **horizontally** we keep only the prefix that all processed strings share, which quickly shrinks the search space.

## Optimal Approach

Use **horizontal scanning**: start with the first string as the tentative prefix and iteratively trim it while comparing with each subsequent string.

## Step-by-Step Algorithm

1. Initialize the prefix as the first string in the array.
2. For each subsequent string, compare it with the current prefix character by character.
3. When a mismatch occurs, truncate the prefix up to the mismatched index.
4. If the prefix becomes empty, return "" immediately.
5. After processing all strings, return the remaining prefix.

## Dry Run

- strs=["flower","flow","flight"]
- prefix="flower"
- compare with "flow": mismatch at index 4 → prefix="flow"
- compare with "flight": mismatch at index 2 → prefix="fl"
- no more strings → return "fl"

---

## Code

```python
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # Edge case: if list is empty (not possible per constraints) return empty string
        if not strs:
            return ""
        # Start with the first string as the tentative prefix
        prefix = strs[0]
        # Iterate over the remaining strings
        for s in strs[1:]:
            # Find the common length between prefix and current string
            i = 0
            # Compare characters until mismatch or end of one string
            while i < len(prefix) and i < len(s) and prefix[i] == s[i]:
                i += 1
            # Trim the prefix to the common part
            prefix = prefix[:i]
            # If at any point the prefix is empty, no common prefix exists
            if not prefix:
                return ""
        return prefix
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n*m)` | Each character of each string is examined at most once until the prefix shortens to the final answer. |
| **Space** | `O(1)` | Only a few variables are used regardless of input size; the prefix is a reference to a substring of the first string. |

## Edge Cases

- Empty string in the array
- All strings are identical
- Only one string in the list
- Strings of varying lengths

---

## Interview Tips

- Clarify constraints and ask if an empty array is possible (though constraints say at least one).
- Mention alternative approaches like vertical scanning or using sorting and compare first and last strings.
- Explain early termination when the prefix becomes empty to improve runtime.
- Discuss trade‑offs of using built‑in functions vs manual character comparison.

## Follow-up Questions

- Can you solve it using **divide and conquer**?
- How would you adapt the solution for Unicode characters?
- What if you need to find the longest common **suffix** instead?

## Key Takeaways

- **Horizontal scanning** efficiently narrows down the answer by iteratively trimming the candidate prefix.
- Early exit when the prefix becomes empty saves unnecessary work.
- Choosing the right direction (horizontal vs vertical) depends on input characteristics.

## Related Problems

- Longest Common Prefix (Trie)
- Find the Duplicate Number
- Maximum Length of Repeated Subarray

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
