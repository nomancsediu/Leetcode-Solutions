# 525. Contiguous Array

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Array and Hashing |
| **Pattern** | Hash Map prefix sum |
| **LeetCode** | [Open problem](https://leetcode.com/problems/contiguous-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a binary array `nums`, return the maximum length of a contiguous subarray with an equal number of `0` and `1`.

 

**Example 1:**

```
Input: nums = [0,1]
Output: 2
Explanation: [0, 1] is the longest contiguous subarray with an equal number of 0 and 1.
```

**Example 2:**

```
Input: nums = [0,1,0]
Output: 2
Explanation: [0, 1] (or [1, 0]) is a longest contiguous subarray with equal number of 0 and 1.
```

**Example 3:**

```
Input: nums = [0,1,1,1,1,1,0,0,0]
Output: 6
Explanation: [1,1,1,0,0,0] is the longest contiguous subarray with equal number of 0 and 1.
```

 

**Constraints:**

	- `1 <= nums.length <= 10^5`

	- `nums[i]` is either `0` or `1`.

---

## Brute Force

Check every subarray and count zeros and ones, O(n^2) time.

## Intuition

Treat 0 as -1 and 1 as +1; a subarray has equal zeros and ones when its cumulative sum is zero, so we need the farthest two equal prefix sums.

## Optimal Approach

Use a **hash map** to store the first index where each prefix sum occurs while scanning the array once.

## Step-by-Step Algorithm

1. **Initialize** a hash map with sum 0 at index -1.
2. **Iterate** through nums, converting 0→-1 and accumulating a running sum.
3. **If** the current sum has been seen before, compute length = current index - first index and update max.
4. **Otherwise**, store the current sum with its index.
5. **Return** the maximum length found.

## Dry Run

- nums=[0,1,1,0,0,1]; map={0:-1}, sum=0, max=0
- i=0, val=0→-1, sum=-1, not in map → map[-1]=0
- i=1, val=1→+1, sum=0, seen at -1 → len=2, max=2
- i=2, val=1→+1, sum=1, not in map → map[1]=2
- i=3, val=0→-1, sum=0, seen at -1 → len=4, max=4
- i=4, val=0→-1, sum=-1, seen at 0 → len=4, max=4
- i=5, val=1→+1, sum=0, seen at -1 → len=6, max=6

---

## Code

```python
class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        # Map from prefix sum to earliest index where it occurs
        prefix_index = {0: -1}
        max_len = 0
        cur_sum = 0
        for i, num in enumerate(nums):
            # Treat 0 as -1, 1 as +1
            cur_sum += -1 if num == 0 else 1
            if cur_sum in prefix_index:
                # Length of subarray with equal 0s and 1s
                max_len = max(max_len, i - prefix_index[cur_sum])
            else:
                # Store first occurrence of this sum
                prefix_index[cur_sum] = i
        return max_len
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Single pass over the array. |
| **Space** | `O(n)` | Hash map may store up to n distinct prefix sums. |

## Edge Cases

- All 0s or all 1s → answer 0
- Array length 1 → answer 0
- Multiple optimal subarrays → return length only

---

## Interview Tips

- Explain why converting 0 to -1 makes the problem a zero‑sum subarray problem.
- Mention handling the initial sum 0 at index -1 to capture subarrays starting at index 0.
- Discuss time/space trade‑off and possible O(1) space if values are limited.

## Follow-up Questions

- Can you solve it with O(1) extra space?
- What if the array contains more than two distinct values?

## Key Takeaways

- **Prefix sum** reduces subarray equality to sum equality.
- Use a **hash map** to remember first occurrence of each sum for longest distance.
- Transforming values (0→-1) is a common trick for balanced binary arrays.

## Related Problems

- LeetCode 525 Contiguous Array
- LeetCode 560 Subarray Sum Equals K
- LeetCode 1124 Longest Well-Performing Interval

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
