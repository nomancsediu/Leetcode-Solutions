# 643. Maximum Average Subarray I

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window |
| **LeetCode** | [Open problem](https://leetcode.com/problems/maximum-average-subarray-i/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose **length is equal to** `k` that has the maximum average value and return this value. Any answer with a calculation error less than `10^-5` will be accepted.

 

**Example 1:**

```
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

**Example 2:**

```
Input: nums = [5], k = 1
Output: 5.00000
```

 

**Constraints:**

	- `n == nums.length`

	- `1 <= k <= n <= 10^5`

	- `-10^4 <= nums[i] <= 10^4`

---

## Brute Force

Check every subarray of length k, compute its sum and average; O(n*k) time.

## Intuition

The **average** of a fixed‑length window is maximized when its **sum** is maximized, because the divisor k is constant. By moving a window one step at a time we can update the sum in O(1) instead of recomputing it.

## Optimal Approach

Use a **sliding window** of size k, maintain the current window sum, and track the maximum sum seen.

## Step-by-Step Algorithm

1. **Initialize** the sum of the first k elements.
2. **Set** max_sum = current sum.
3. For each index i from k to n‑1, **slide** the window: subtract nums[i‑k] and add nums[i] to the current sum.
4. **Update** max_sum if the new sum is larger.
5. After the loop, **return** max_sum / k as a float.

## Dry Run

- nums=[1,12,-5,-6,50,3], k=4
- Initial sum = 1+12+(-5)+(-6)=2, max_sum=2
- i=4: sum = 2 - 1 + 50 = 51, max_sum=51
- i=5: sum = 51 - 12 + 3 = 42, max_sum stays 51
- Result = 51/4 = 12.75

---

## Code

```python
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        # sum of first k elements
        window_sum = sum(nums[:k])
        max_sum = window_sum
        # slide the window through the array
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            if window_sum > max_sum:
                max_sum = window_sum
        return max_sum / k
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is added and removed from the window exactly once. |
| **Space** | `O(1)` | Only a few scalar variables are used regardless of input size. |

## Edge Cases

- k equals n (the whole array).
- All numbers are negative.
- Array length 1.

---

## Interview Tips

- Clarify that k is fixed, so maximizing average equals maximizing sum.
- Mention handling of large inputs and using integers for sum to avoid precision loss.
- Explain why a sliding window works: constant‑time update when the window moves.

## Follow-up Questions

- How would you modify the solution for variable window sizes?
- Can you find the subarray with maximum average for any length >= k?

## Key Takeaways

- **Sliding window** is ideal for fixed‑size contiguous subarray problems.
- Maintain **running sum** to achieve O(1) updates.
- When the divisor is constant, **maximizing average** reduces to **maximizing sum**.

## Related Problems

- Maximum Average Subarray II
- Longest Subarray with At Most K Distinct Integers
- Subarray Sum Equals K

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
