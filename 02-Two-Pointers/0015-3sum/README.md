# 15. 3Sum

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/3sum/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an integer array nums, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, and `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

Notice that the solution set must not contain duplicate triplets.

 

**Example 1:**

```
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.
```

**Example 2:**

```
Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.
```

**Example 3:**

```
Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.
```

 

**Constraints:**

	- `3 <= nums.length <= 3000`

	- `-10^5 <= nums[i] <= 10^5`

---

## Brute Force

Check every triple with three nested loops, O(n^3) time, and store unique results using a set.

## Intuition

After sorting, the array’s order lets us fix one element and move two pointers inward to find the remaining two numbers. Because the list is sorted, we can **skip duplicates** easily and decide pointer movement by the sign of the current sum.

## Optimal Approach

Use the **Two‑Pointer** technique on a sorted array, fixing each element as the first member of the triplet and then searching for a pair that sums to the negative of that element.

## Step-by-Step Algorithm

1. Sort the input array.
2. Iterate index i from 0 to n‑3; if i>0 and nums[i]==nums[i‑1] skip to avoid duplicate first elements.
3. Set left=i+1 and right=n‑1. While left<right compute s=nums[i]+nums[left]+nums[right].
4. If s==0, record the triplet, then move left and right past any duplicates; if s<0 increment left; else decrement right.

## Dry Run

- Input [-1,0,1,2,-1,-4] → sorted [-4,-1,-1,0,1,2]
- i=0, nums[i]=-4, left=1,right=5 → sum=-3<0 → left=2
- left=2,right=5 → sum=-3<0 → left=3
- left=3,right=5 → sum=-1<0 → left=4
- left=4,right=5 → sum=-1<0 → left=5 stop
- i=1, nums[i]=-1, left=2,right=5 → sum=1>0 → right=4
- left=2,right=4 → sum=0 → add [-1,-1,2], move left to 3,right to 3 stop
- i=2 skipped because duplicate of previous -1
- i=3, nums[i]=0, left=4,right=5 → sum=3>0 → right=4 stop
- Result [[-1,-1,2],[-1,0,1]]

---

## Code

```python
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n - 2):
            # skip duplicate first elements
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, n - 1
            while left < right:
                s = nums[i] + nums[left] + nums[right]
                if s == 0:
                    res.append([nums[i], nums[left], nums[right]])
                    # move left and right past duplicates
                    left_val, right_val = nums[left], nums[right]
                    while left < right and nums[left] == left_val:
                        left += 1
                    while left < right and nums[right] == right_val:
                        right -= 1
                elif s < 0:
                    left += 1
                else:
                    right -= 1
        return res
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n^2)` | The outer loop runs O(n) and the inner two‑pointer scan runs O(n) total for each i. |
| **Space** | `O(1)` | Only a few indices and the output list are used; sorting can be done in‑place. |

## Edge Cases

- All zeros, e.g., [0,0,0,0]
- No possible triplet, e.g., [1,2,3]
- Array length exactly 3
- Large negative and positive values causing overflow (handled by Python)

---

## Interview Tips

- Mention sorting first to enable two‑pointer and duplicate skipping.
- Explain why moving left/right based on sum sign is correct because the array is sorted.
- State the importance of skipping duplicates at each level to guarantee unique triplets.
- If asked, discuss how the algorithm degrades to O(n^2) in the worst case but is optimal for this problem.

## Follow-up Questions

- Can you modify the solution to return triplets that sum to a target other than zero?
- How would you adapt the algorithm to count the number of such triplets instead of listing them?
- What if the input array is already sorted—how does that affect the complexity?

## Key Takeaways

- **Sorting + Two Pointers** turns a cubic problem into quadratic.
- **Duplicate skipping** is essential for uniqueness in combination problems.
- The **two‑pointer scan** works whenever the search space is monotonic after sorting.

## Related Problems

- Two Sum II - Input array is sorted
- 3Sum Closest
- 4Sum

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
