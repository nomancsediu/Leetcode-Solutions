# 162. Find Peak Element

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/find-peak-element/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

A peak element is an element that is strictly greater than its neighbors.

Given a **0-indexed** integer array `nums`, find a peak element, and return its index. If the array contains multiple peaks, return the index to **any of the peaks**.

You may imagine that `nums[-1] = nums[n] = -∞`. In other words, an element is always considered to be strictly greater than a neighbor that is outside the array.

You must write an algorithm that runs in `O(log n)` time.

 

**Example 1:**

```
Input: nums = [1,2,3,1]
Output: 2
Explanation: 3 is a peak element and your function should return the index number 2.
```

**Example 2:**

```
Input: nums = [1,2,1,3,5,6,4]
Output: 5
Explanation: Your function can return either index number 1 where the peak element is 2, or index number 5 where the peak element is 6.
```

 

**Constraints:**

	- `1 <= nums.length <= 1000`

	- `-2^31 <= nums[i] <= 2^31 - 1`

	- `nums[i] != nums[i + 1]` for all valid `i`.

---

## Brute Force

Scan the array linearly and return the first index i where nums[i] > nums[i-1] and nums[i] > nums[i+1]; O(n) time

## Intuition

Because the array ends are treated as -∞, any upward slope guarantees a peak on the right side, and any downward slope guarantees a peak on the left side. By comparing a middle element with its right neighbor we can decide which half must contain a peak, allowing us to discard the other half each step.

## Optimal Approach

Use **binary search** on the index space, repeatedly narrowing the interval based on the comparison between mid and mid+1.

## Step-by-Step Algorithm

1. Initialize low = 0, high = len(nums) - 1.
2. While low < high: compute mid = (low + high) // 2.
3. If nums[mid] < nums[mid+1], the peak lies to the right, set low = mid + 1; else the peak is at mid or left, set high = mid.
4. When loop ends, low == high and points to a peak index; return low.

## Dry Run

- Array = [1,2,3,1]; low=0,high=3; mid=1 -> nums[1]=2 < nums[2]=3 so low=2;
- Now low=2,high=3; mid=2 -> nums[2]=3 > nums[3]=1 so high=2;
- Loop ends, return index 2 (value 3).

---

## Code

```python
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            # If mid element is less than its right neighbor, peak must be right side
            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid
        return low
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the search interval. |
| **Space** | `O(1)` | Only a few integer variables are used. |

## Edge Cases

- Single element array
- Strictly increasing array
- Strictly decreasing array
- Peak at the first or last position

---

## Interview Tips

- Mention the -∞ virtual boundaries to justify edge handling.
- Explain why the comparison with the right neighbor is sufficient.
- State that the array has no equal adjacent elements, guaranteeing strict monotonicity in each step.

## Follow-up Questions

- Can you modify the algorithm to find any peak in O(log n) without using extra space?
- What if the array could contain equal adjacent values?
- How would you extend this to a 2‑D matrix peak problem?

## Key Takeaways

- **Binary search on answer space** can be applied when a monotonic condition directs the search direction.
- **Neighbor comparison** lets you decide which half must contain a solution.
- **Virtual boundaries** simplify edge cases.

## Related Problems

- Find Minimum in Rotated Sorted Array
- Search in Rotated Sorted Array
- Maximum Subarray
- Find Peak Element II (2D)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
