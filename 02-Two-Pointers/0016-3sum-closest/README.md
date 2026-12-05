# 16. 3Sum Closest

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/3sum-closest/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an integer array `nums` of length `n` and an integer `target`.

Find three integers at **distinct indices** in `nums` such that the sum is **closest** to `target`.

Return the sum of the three integers.

You may assume that each input would have **exactly** one solution.

 

**Example 1:**

```
Input: nums = [-1,2,1,-4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).
```

**Example 2:**

```
Input: nums = [0,0,0], target = 1
Output: 0
Explanation: The sum that is closest to the target is 0. (0 + 0 + 0 = 0).
```

 

**Constraints:**

	- `3 <= nums.length <= 500`

	- `-1000 <= nums[i] <= 1000`

	- `-10^4 <= target <= 10^4`

---

## Brute Force

Check every triple with three nested loops, compute the absolute difference to target and keep the best; time O(n^3) and O(1) extra space.

## Intuition

Sorting the array lets us treat the problem as a search for a pair that together with a fixed element gets close to the target. By moving two pointers inward we can **monotonically adjust** the sum, discarding combinations that are guaranteed to be farther away.

## Optimal Approach

After sorting, we iterate each index as the first element and use the **two‑pointer** technique on the remaining sub‑array to find the best complementary pair.

## Step-by-Step Algorithm

1. Sort nums ascending.
2. Initialize best_sum with the sum of the first three elements.
3. For each index i from 0 to n‑3: set left=i+1, right=n‑1; while left<right: compute cur=nums[i]+nums[left]+nums[right]; if |cur‑target| < |best_sum‑target| update best_sum; if cur == target return target; else if cur < target move left++ to increase sum; else move right-- to decrease sum.
4. After the loop return best_sum.

## Dry Run

- nums=[-1,2,1,-4], target=1 → sorted [-4,-1,1,2]; best_sum=-4+-1+1=-4; i=0 (-4): left=1(-1),right=3(2) cur=-3 diff4<3? no; cur<target → left=2(1) cur=-1 diff2<3 update best_sum=-1; cur<target left=3 stop; i=1 (-1): left=2(1),right=3(2) cur=2 diff1<2 update best_sum=2; cur>target right-- stops; return 2.

---

## Code

```python
class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        # start with a feasible sum
        best_sum = nums[0] + nums[1] + nums[2]
        for i in range(n - 2):
            left, right = i + 1, n - 1
            while left < right:
                cur = nums[i] + nums[left] + nums[right]
                # update best if closer to target
                if abs(cur - target) < abs(best_sum - target):
                    best_sum = cur
                if cur == target:
                    return target  # exact match
                elif cur < target:
                    left += 1  # need a larger sum
                else:
                    right -= 1  # need a smaller sum
        return best_sum
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n^2)` | We have one outer loop and a linear two‑pointer scan for each iteration. |
| **Space** | `O(1)` | Only a few index variables are used besides the input array. |

## Edge Cases

- Array contains many duplicate values
- All numbers are negative or all positive
- Target far outside the possible sum range

---

## Interview Tips

- State the need to sort first and why it enables two pointers
- Explain how moving the left/right pointer changes the sum monotonically
- Mention early exit when cur equals target
- Clarify handling of duplicates is not required because we only need a sum, not unique triples

## Follow-up Questions

- Can you solve it with O(n^2) time but O(n) extra space for faster look‑ups?
- How would you modify the solution to return the actual three numbers?
- What if the array is extremely large and cannot be fully sorted in memory?

## Key Takeaways

- **Sorting + Two Pointers** turns a cubic search into quadratic
- **Monotonic pointer movement** lets us prune the search space efficiently
- Maintain a **global best** while scanning

## Related Problems

- 3Sum
- Two Sum II - Input array is sorted
- 4Sum
- Closest Binary Search Tree Value

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
