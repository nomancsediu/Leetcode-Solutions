# 704. Binary Search

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/binary-search/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array of integers `nums` which is sorted in ascending order, and an integer `target`, write a function to search `target` in `nums`. If `target` exists, then return its index. Otherwise, return `-1`.

You must write an algorithm with `O(log n)` runtime complexity.

 

**Example 1:**

```
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4
```

**Example 2:**

```
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1
```

 

**Constraints:**

	- `1 <= nums.length <= 10^4`

	- `-10^4 < nums[i], target < 10^4`

	- All the integers in `nums` are **unique**.

	- `nums` is sorted in ascending order.

---

## Brute Force

Linearly scan the array checking each element until you find the target, O(n) time.

## Intuition

Because the array is sorted, you can repeatedly discard half of the remaining elements. **Midpoint comparison** tells you whether the target lies to the left or right, guaranteeing logarithmic steps.

## Optimal Approach

Use **binary search** on the sorted array, maintaining low and high pointers and narrowing the interval until the target is found or the interval is empty.

## Step-by-Step Algorithm

1. Initialize low = 0 and high = len(nums) - 1.
2. While low <= high, compute mid = (low + high) // 2.
3. If nums[mid] == target, return mid.
4. If nums[mid] < target, move low to mid + 1; otherwise move high to mid - 1.
5. If the loop ends without finding the target, return -1.

## Dry Run

- nums=[-1,0,3,5,9,12], target=9: low=0,high=5,mid=2->nums[2]=3<9 so low=3
- low=3,high=5,mid=4->nums[4]=9==target, return 4

---

## Code

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2  # avoid overflow
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the search interval. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Single-element array
- Target smaller than the first element
- Target larger than the last element
- Array with negative numbers

---

## Interview Tips

- State that the array is sorted and that binary search achieves O(log n).
- Mention handling of overflow when computing mid (use low + (high-low)//2).
- Clarify whether the array may contain duplicates (here it does not).
- Discuss returning -1 when not found.

## Follow-up Questions

- How would you modify the code to return the insertion position if the target is not present?
- Can you implement binary search recursively?
- What changes are needed for a descending sorted array?

## Key Takeaways

- **Binary search** is the go‑to technique for searching in sorted data.
- Always maintain **invariant** low <= high and adjust pointers correctly.
- Be careful with **mid calculation** to avoid overflow.

## Related Problems

- Search Insert Position
- Find First and Last Position of Element in Sorted Array
- Guess Number Higher or Lower

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
