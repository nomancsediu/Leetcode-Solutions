# 278. First Bad Version

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/first-bad-version/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are a product manager and currently leading a team to develop a new product. Unfortunately, the latest version of your product fails the quality check. Since each version is developed based on the previous version, all the versions after a bad version are also bad.

Suppose you have `n` versions `[1, 2, ..., n]` and you want to find out the first bad one, which causes all the following ones to be bad.

You are given an API `bool isBadVersion(version)` which returns whether `version` is bad. Implement a function to find the first bad version. You should minimize the number of calls to the API.

 

**Example 1:**

```
Input: n = 5, bad = 4
Output: 4
Explanation:
call isBadVersion(3) -> false
call isBadVersion(5) -> true
call isBadVersion(4) -> true
Then 4 is the first bad version.
```

**Example 2:**

```
Input: n = 1, bad = 1
Output: 1
```

 

**Constraints:**

	- `1 <= bad <= n <= 2^31 - 1`

---

## Brute Force

Check each version from 1 to n sequentially until a bad one is found, O(n) time

## Intuition

Because all versions after the first bad are also bad, the sequence of results is monotonic (false…false, true…true). **Binary search** can exploit this monotonicity to halve the search space each step, guaranteeing O(log n) calls to the API.

## Optimal Approach

Use **binary search** on the version range [1, n] and move the right bound when a mid version is bad, otherwise move the left bound.

## Step-by-Step Algorithm

1. Initialize left = 1 and right = n.
2. While left < right, compute mid = left + (right-left)//2 to avoid overflow.
3. If isBadVersion(mid) is true, set right = mid because the first bad version is at mid or before it.
4. Else set left = mid + 1 because the first bad version must be after mid.
5. When the loop ends, left == right and points to the first bad version.

## Dry Run

- n=5, bad=4. left=1,right=5 -> mid=3, isBadVersion(3)=false -> left=4
- left=4,right=5 -> mid=4, isBadVersion(4)=true -> right=4
- loop ends, left=4 is answer

---

## Code

```python
class Solution:
    def firstBadVersion(self, n: int) -> int:
        """Binary search for the first bad version.
        The API isBadVersion(version) is provided by the platform.
        """
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                # mid could be the first bad, keep it in the range
                right = mid
            else:
                # first bad must be after mid
                left = mid + 1
        return left
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the interval size |
| **Space** | `O(1)` | Only a few integer variables are used |

## Edge Cases

- n=1 (single version)
- bad version is the first one (1)
- bad version is the last one (n)

---

## Interview Tips

- Clarify that isBadVersion is O(1) and we want to minimize its calls
- Explain why overflow is avoided with left + (right-left)//2
- Mention that the loop condition left<right ensures termination
- State that the algorithm works for the maximum constraint 2^31-1

## Follow-up Questions

- Can you modify the solution to handle a situation where the API might be unreliable?
- What if we need to find the last good version instead of the first bad?
- How would you adapt the approach if versions are stored in an array instead of an API?

## Key Takeaways

- **Monotonic predicate** enables binary search on answer space
- **Mid calculation** should avoid overflow in languages with fixed‑size integers
- **Loop invariant** left is always a candidate for first bad version

## Related Problems

- Find Minimum in Rotated Sorted Array
- Search Insert Position
- Guess Number Higher or Lower

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
