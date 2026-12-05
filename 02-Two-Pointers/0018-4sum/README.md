# 18. 4Sum

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/4sum/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array `nums` of `n` integers, return an array of all the **unique** quadruplets `[nums[a], nums[b], nums[c], nums[d]]` such that:

	- `0 <= a, b, c, d < n`

	- `a`, `b`, `c`, and `d` are **distinct**.

	- `nums[a] + nums[b] + nums[c] + nums[d] == target`

You may return the answer in **any order**.

 

**Example 1:**

```
Input: nums = [1,0,-1,0,-2,2], target = 0
Output: [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
```

**Example 2:**

```
Input: nums = [2,2,2,2,2], target = 8
Output: [[2,2,2,2]]
```

 

**Constraints:**

	- `1 <= nums.length <= 200`

	- `-10^9 <= nums[i] <= 10^9`

	- `-10^9 <= target <= 10^9`

---

## Brute Force

Enumerate all 4‑tuples with four nested loops and check the sum, which is O(n^4) and infeasible for n up to 200.

## Intuition

By sorting the array we can fix the first two numbers and then use a **two‑pointer** sweep for the remaining two, which lets us move pointers based on the current sum, eliminating many combinations and guaranteeing sorted quadruplets for easy duplicate removal.

## Optimal Approach

Sort the array and iterate with two outer loops for the first two elements, then apply the **two‑pointer** technique on the sub‑array to find pairs that complete the target sum.

## Step-by-Step Algorithm

1. Sort **nums**.
2. Loop index **i** from 0 to n‑4, skip duplicates of nums[i].
3. Loop index **j** from i+1 to n‑3, skip duplicates of nums[j].
4. Set two pointers **left = j+1** and **right = n‑1**; while left < right compute current sum.
5. If sum equals target, record the quadruplet and move both pointers past any duplicates.
6. If sum < target, increment **left**; else decrement **right**.
7. Continue until all i, j combinations are processed.

## Dry Run

- nums = [1,0,-1,0,-2,2], target = 0 → sorted = [-2,-1,0,0,1,2].
- i=0 (-2), j=1 (-1), left=2 (0), right=5 (2) → sum = -1 < 0 → left++. 
- left=3 (0) sum = -1 < 0 → left++. 
- left=4 (1) sum = 0 → record [-2,-1,1,2], move left to 5, right to 4 → loop ends.
- Continue j=2 (0) etc., eventually find [-2,0,0,2] and [-1,0,0,1].

---

## Code

```python
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n - 3):
            # skip duplicate a
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            # early termination
            if nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target:
                break
            if nums[i] + nums[n - 3] + nums[n - 2] + nums[n - 1] < target:
                continue
            for j in range(i + 1, n - 2):
                # skip duplicate b
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                left, right = j + 1, n - 1
                while left < right:
                    cur = nums[i] + nums[j] + nums[left] + nums[right]
                    if cur == target:
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        # move left and right past duplicates
                        left_val, right_val = nums[left], nums[right]
                        while left < right and nums[left] == left_val:
                            left += 1
                        while left < right and nums[right] == right_val:
                            right -= 1
                    elif cur < target:
                        left += 1
                    else:
                        right -= 1
        return res
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n^3)` | Two outer loops (n^2) and a linear two‑pointer scan (n) for each pair. |
| **Space** | `O(1)` | Only a few index variables and the output list are used; sorting can be done in‑place. |

## Edge Cases

- Array length less than 4 → return []
- All numbers identical and sum matches target
- Large positive/negative values causing overflow (use Python int)
- Multiple duplicates that must be skipped

---

## Interview Tips

- State that you will sort first to simplify duplicate handling and enable two‑pointer search.
- Explain how skipping duplicates at each level guarantees unique quadruplets.
- Mention the overall time complexity and why it is acceptable for n ≤ 200.
- If asked, discuss how to adapt the solution for k‑sum using recursion.

## Follow-up Questions

- How would you generalize this to k‑sum?
- Can you solve it without sorting, using hash maps?
- What is the best possible time complexity for 4‑sum?

## Key Takeaways

- **Sorting + two pointers** is a powerful pattern for sum problems.
- Skipping duplicates at every level prevents repeated results.
- The same framework extends from 2‑sum up to k‑sum.

## Related Problems

- 2Sum
- 3Sum
- 3Sum Closest
- 4Sum II

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
