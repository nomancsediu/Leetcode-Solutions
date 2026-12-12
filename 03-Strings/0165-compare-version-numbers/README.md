# 165. Compare Version Numbers

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Two Pointers / Split and Compare |
| **LeetCode** | [Open problem](https://leetcode.com/problems/compare-version-numbers/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two **version strings**, `version1` and `version2`, compare them. A version string consists of **revisions** separated by dots `'.'`. The **value of the revision** is its **integer conversion** ignoring leading zeros.

To compare version strings, compare their revision values in **left-to-right order**. If one of the version strings has fewer revisions, treat the missing revision values as `0`.

Return the following:

	- If `version1 < version2`, return -1.

	- If `version1 > version2`, return 1.

	- Otherwise, return 0.

 

**Example 1:**

**Input:** version1 = "1.2", version2 = "1.10"

**Output:** -1

**Explanation:**

version1's second revision is "2" and version2's second revision is "10": 2 < 10, so version1 < version2.

**Example 2:**

**Input:** version1 = "1.01", version2 = "1.001"

**Output:** 0

**Explanation:**

Ignoring leading zeroes, both "01" and "001" represent the same integer "1".

**Example 3:**

**Input:** version1 = "1.0", version2 = "1.0.0.0"

**Output:** 0

**Explanation:**

version1 has less revisions, which means every missing revision are treated as "0".

 

**Constraints:**

	- `1 <= version1.length, version2.length <= 500`

	- `version1` and `version2` only contain digits and `'.'`.

	- `version1` and `version2` **are valid version numbers**.

	- All the given revisions in `version1` and `version2` can be stored in a **32-bit integer**.

---

## Brute Force

Split both strings into lists of revisions and compare each pair using nested loops; O(n*m) where n and m are number of revisions, which is unnecessary because we can iterate in a single pass.

## Intuition

The versions are just sequences of integer tokens separated by dots. By **normalizing** each token to its integer value (ignoring leading zeros) we can compare them one‑by‑one. Missing tokens are treated as zero, so we only need to iterate up to the longer length.

## Optimal Approach

Use **two‑pointer** style iteration over the split revision arrays, converting each token to int on the fly and comparing the values.

## Step-by-Step Algorithm

1. Split `version1` and `version2` by '.' into two lists of strings.
2. Initialize two indices i and j to 0.
3. While i < len(list1) or j < len(list2): convert current token to int (or 0 if index out of range), compare the two integers, and return -1 or 1 on first difference.
4. If loop finishes without returning, all revisions are equal, so return 0.

## Dry Run

- version1='1.2', version2='1.10'
- list1=['1','2'], list2=['1','10']
- i=0: a=1,b=1 → equal
- i=1: a=2,b=10 → a<b → return -1

---

## Code

```python
class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        # Split both version strings into revision tokens
        revs1 = version1.split('.')
        revs2 = version2.split('.')
        i, j = 0, 0
        n1, n2 = len(revs1), len(revs2)
        while i < n1 or j < n2:
            # Get integer value of current revision, default 0 if out of range
            v1 = int(revs1[i]) if i < n1 else 0
            v2 = int(revs2[j]) if j < n2 else 0
            if v1 < v2:
                return -1
            if v1 > v2:
                return 1
            i += 1
            j += 1
        return 0
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | We scan each revision once; n is the total number of revisions in the longer string. |
| **Space** | `O(1)` | Only constant extra variables are used besides the input split lists (which can be considered O(1) extra because they reference the original strings). |

## Edge Cases

- Trailing zeros like "1.0.0" vs "1"
- Leading zeros in a revision, e.g., "001"
- Very long version strings up to 500 characters
- Only one revision, e.g., "0" vs "0.0.0"

---

## Interview Tips

- Clarify that leading zeros are ignored by converting to int
- Mention handling of different lengths by treating missing revisions as 0
- State that Python's int conversion safely handles up to 32‑bit values as required
- Discuss time/space trade‑off if you avoid storing the split lists by iterating with pointers over the raw strings

## Follow-up Questions

- Can you solve it without using split (i.e., O(1) extra space)?
- How would you modify the solution if revisions could be arbitrarily large (beyond 32‑bit)?
- What if the version strings could contain non‑numeric characters?

## Key Takeaways

- **Tokenization** of a delimited string is a common first step
- **Two‑pointer** traversal lets you compare two sequences of different lengths easily
- Treat missing elements as a **default value** (zero) to simplify logic

## Related Problems

- Compare Strings Lexicographically
- Number of Segments in a String
- Maximum Number of Words Found in Sentences

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
