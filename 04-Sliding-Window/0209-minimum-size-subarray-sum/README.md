# 209. Minimum Size Subarray Sum

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window / Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/minimum-size-subarray-sum/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array of positive integers `nums` and a positive integer `target`, return the **minimal length** of a subarray whose sum is greater than or equal to `target`. If there is no such subarray, return `0` instead.

 

**Example 1:**

```
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.
```

**Example 2:**

```
Input: target = 4, nums = [1,4,4]
Output: 1
```

**Example 3:**

```
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
```

 

**Constraints:**

	- `1 <= target <= 10^9`

	- `1 <= nums.length <= 10^5`

	- `1 <= nums[i] <= 10^4`

 

**Follow up:** If you have figured out the `O(n)` solution, try coding another solution of which the time complexity is `O(n log(n))`.

---

## Brute Force

Check every possible subarray, compute its sum and keep the minimum length; O(n^2) time.

## Intuition

Because all numbers are positive, expanding the right end of a window only increases the sum, and shrinking the left end only decreases it. This monotonicity lets us move two pointers linearly to maintain a sum ≥ target and record the smallest window.

## Optimal Approach

Use a **sliding window** with two pointers (left and right) and a running sum. When the sum reaches or exceeds the target, try to shrink the window from the left to find the minimal length.

## Step-by-Step Algorithm

1. Initialize left = 0, current_sum = 0, min_len = infinity.
2. Iterate right from 0 to len(nums)-1, adding nums[right] to current_sum.
3. While current_sum >= target, update min_len with (right-left+1) and subtract nums[left] from current_sum, then increment left.
4. After the loop, if min_len is still infinity return 0, else return min_len.

## Dry Run

- target=7, nums=[2,3,1,2,4,3]
- right=0, sum=2 (<7) → no shrink
- right=1, sum=5 (<7) → no shrink
- right=2, sum=6 (<7) → no shrink
- right=3, sum=8 (>=7) → min_len=4, shrink left: sum=6, left=1
- right=4, sum=10 (>=7) → min_len=3, shrink left: sum=7, left=2 → min_len=3, shrink left: sum=4, left=3
- right=5, sum=7 (>=7) → min_len=2, shrink left: sum=5, left=4
- End loop, return 2.

---

## Code

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        current_sum = 0
        min_len = float('inf')
        for right, val in enumerate(nums):
            current_sum += val
            # shrink window while we satisfy the condition
            while current_sum >= target:
                min_len = min(min_len, right - left + 1)
                current_sum -= nums[left]
                left += 1
        return 0 if min_len == float('inf') else min_len
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is added to and removed from the sum at most once. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- No subarray meets the target → return 0
- Single element >= target → answer is 1
- All elements are small and total sum < target

---

## Interview Tips

- Mention that positivity of nums is crucial for the sliding‑window guarantee.
- Explain how you maintain the invariant: current_sum is the sum of the window [left, right].
- Discuss how you would handle the O(n log n) version using prefix sums + binary search.

## Follow-up Questions

- How would you solve it if numbers could be negative?
- Can you achieve O(n log n) without two pointers?
- What if you need to return the actual subarray instead of its length?

## Key Takeaways

- **Sliding window** works when the condition is monotonic with respect to window expansion.
- Maintain a **running sum** to avoid recomputing sums from scratch.
- Two pointers give a linear‑time solution for many minimum/maximum subarray length problems.

## Related Problems

- 209. Minimum Size Subarray Sum
- 3. Longest Substring Without Repeating Characters
- 76. Minimum Window Substring
- 862. Shortest Subarray with Sum at Least K

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
