# 1004. Max Consecutive Ones III

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window (Two Pointers) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/max-consecutive-ones-iii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a binary array `nums` and an integer `k`, return the maximum number of consecutive `1`'s in the array if you can flip at most `k` `0`'s.

 

**Example 1:**

```
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
```

**Example 2:**

```
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
```

 

**Constraints:**

	- `1 <= nums.length <= 10^5`

	- `nums[i]` is either 0 or 1.

	- `0 <= k <= nums.length`

---

## Brute Force

Check every possible subarray, count zeros and ensure ≤k; O(n^2) time and O(1) space.

## Intuition

The longest window with at most k zeros can be expanded greedily; when the zero count exceeds k we shrink from the left until it is valid again. **Maintaining a window** gives the optimal length without revisiting elements.

## Optimal Approach

Use a **sliding window** with two pointers (left and right) and a counter for zeros inside the window. Expand right, and when zeros>k move left to restore the constraint.

## Step-by-Step Algorithm

1. Initialize left=0, zero_count=0, max_len=0.
2. Iterate right from 0 to n‑1: if nums[right]==0 increment zero_count.
3. While zero_count>k, move left forward; if nums[left]==0 decrement zero_count, then left++.
4. Update max_len = max(max_len, right‑left+1) after each iteration.

## Dry Run

- nums=[1,1,0,0,1], k=1
- right=0 → val=1, zero_count=0, max_len=1
- right=1 → val=1, zero_count=0, max_len=2
- right=2 → val=0, zero_count=1, max_len=3
- right=3 → val=0, zero_count=2>k → shrink: left=0→1 (val=1), left=1→2 (val=1), left=2 (val=0) zero_count-- to1, left=3; window length=1, max_len stays3
- right=4 → val=1, zero_count=1, window [3,4] length2, max_len remains3

---

## Code

```python
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zero_count = 0
        max_len = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            # shrink window until zero_count <= k
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            # update answer
            max_len = max(max_len, right - left + 1)
        return max_len
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is visited at most twice, once by right and once by left. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- All ones (k any) → answer = n
- All zeros with k=0 → answer = 0
- k equals array length → answer = n
- Single element array

---

## Interview Tips

- State the invariant: the window always contains ≤k zeros.
- Explain why moving left only when necessary keeps the window maximal.
- Mention that the algorithm is linear because pointers only move forward.
- Discuss handling of edge cases before coding.

## Follow-up Questions

- Can you modify the solution to return the actual subarray indices?
- What if flipping costs differ for each zero?
- How would you solve it if the array were a stream?

## Key Takeaways

- **Sliding window** is ideal for problems asking for longest/shortest subarray with a constraint.
- Maintain a **count variable** (zeros, odds, etc.) to enforce the constraint efficiently.
- Only move pointers forward → **O(n) time, O(1) space**.

## Related Problems

- Longest Substring with At Most K Distinct Characters
- Fruit Into Baskets (LeetCode 904)
- Maximum Size Subarray Sum Equals k (LeetCode 325)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
