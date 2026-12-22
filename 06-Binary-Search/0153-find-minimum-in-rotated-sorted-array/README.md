# 153. Find Minimum in Rotated Sorted Array

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search on Rotated Array |
| **LeetCode** | [Open problem](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Suppose an array of length `n` sorted in ascending order is **rotated** between `1` and `n` times. For example, the array `nums = [0,1,2,4,5,6,7]` might become:

	- `[4,5,6,7,0,1,2]` if it was rotated `4` times.

	- `[0,1,2,4,5,6,7]` if it was rotated `7` times.

Notice that **rotating** an array `[a[0], a[1], a[2], ..., a[n-1]]` 1 time results in the array `[a[n-1], a[0], a[1], a[2], ..., a[n-2]]`.

Given the sorted rotated array `nums` of **unique** elements, return the minimum element of this array.

You must write an algorithm that runs in `O(log n) time`.

 

**Example 1:**

```
Input: nums = [3,4,5,1,2]
Output: 1
Explanation: The original array was [1,2,3,4,5] rotated 3 times.
```

**Example 2:**

```
Input: nums = [4,5,6,7,0,1,2]
Output: 0
Explanation: The original array was [0,1,2,4,5,6,7] and it was rotated 4 times.
```

**Example 3:**

```
Input: nums = [11,13,15,17]
Output: 11
Explanation: The original array was [11,13,15,17] and it was rotated 4 times.
```

 

**Constraints:**

	- `n == nums.length`

	- `1 <= n <= 5000`

	- `-5000 <= nums[i] <= 5000`

	- All the integers of `nums` are **unique**.

	- `nums` is sorted and rotated between `1` and `n` times.

---

## Brute Force

Scan the array linearly and return the smallest element, O(n) time.

## Intuition

Because the array is sorted then rotated, one half of any sub‑array is always sorted. The **minimum** is the only element where the previous element is larger, so we can discard the sorted half each step and converge to the pivot in **logarithmic** time.

## Optimal Approach

Use **binary search** to repeatedly compare the middle element with the rightmost element, deciding which side contains the unsorted (pivot) part where the minimum resides.

## Step-by-Step Algorithm

1. Initialize low = 0, high = len(nums) - 1.
2. While low < high, compute mid = (low + high) // 2.
3. If nums[mid] > nums[high], the minimum is to the right of mid, set low = mid + 1.
4. Else, the minimum is at mid or to the left, set high = mid.
5. When loop ends, low == high pointing to the minimum; return nums[low].

## Dry Run

- Array = [4,5,6,7,0,1,2]; low=0,high=6,mid=3 -> nums[mid]=7 > nums[high]=2, so low=4.
- Now low=4,high=6,mid=5 -> nums[mid]=1 <= nums[high]=2, so high=5.
- low=4,high=5,mid=4 -> nums[mid]=0 <= nums[high]=1, so high=4.
- Loop ends, low=4, return nums[4]=0.

---

## Code

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            # If mid element is greater than the rightmost element,
            # the minimum must be to the right of mid.
            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                # Otherwise the minimum is at mid or to the left.
                high = mid
        return nums[low]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the search interval. |
| **Space** | `O(1)` | Only a few integer variables are used. |

## Edge Cases

- Array not rotated (already sorted)
- Array of length 1
- Minimum at the last index

---

## Interview Tips

- Clarify that all elements are unique, so no equal‑value ambiguity.
- Explain why comparing with nums[high] tells which side is unsorted.
- Mention handling the case when the array is not rotated (nums[0] is the answer).
- State the loop invariant: the minimum is always within [low, high].

## Follow-up Questions

- How would you modify the solution if duplicates were allowed?
- Can you find the number of rotations instead of the minimum?
- What if you need to search for a target value in the rotated array?

## Key Takeaways

- **Binary search** can be applied to any monotonic condition, not just sorted arrays.
- Identify the **sorted half** to discard it each step.
- The **pivot** (minimum) is the point where order breaks, detectable via neighbor comparison.

## Related Problems

- Search in Rotated Sorted Array
- Find Minimum in Rotated Sorted Array II
- Find Peak Element
- Find First and Last Position of Element in Sorted Array

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
