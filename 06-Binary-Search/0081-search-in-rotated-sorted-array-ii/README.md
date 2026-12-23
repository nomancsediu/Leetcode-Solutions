# 81. Search in Rotated Sorted Array II

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Modified Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

There is an integer array `nums` sorted in non-decreasing order (not necessarily with **distinct** values).

Before being passed to your function, `nums` is **rotated** at an unknown pivot index `k` (`0 <= k < nums.length`) such that the resulting array is `[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]` (**0-indexed**). For example, `[0,1,2,4,4,4,5,6,6,7]` might be rotated at pivot index `5` and become `[4,5,6,6,7,0,1,2,4,4]`.

Given the array `nums` **after** the rotation and an integer `target`, return `true` if `target` is in `nums`, or `false` if it is not in `nums`.

You must decrease the overall operation steps as much as possible.

 

**Example 1:**

```
Input: nums = [2,5,6,0,0,1,2], target = 0
Output: true
```
**Example 2:**

```
Input: nums = [2,5,6,0,0,1,2], target = 3
Output: false
```

 

**Constraints:**

	- `1 <= nums.length <= 5000`

	- `-10^4 <= nums[i] <= 10^4`

	- `nums` is guaranteed to be rotated at some pivot.

	- `-10^4 <= target <= 10^4`

 

**Follow up:** This problem is similar to Search in Rotated Sorted Array, but `nums` may contain **duplicates**. Would this affect the runtime complexity? How and why?

---

## Brute Force

Linearly scan the array checking each element, O(n) time

## Intuition

Even with duplicates the array consists of two sorted sub‑arrays separated by a pivot. By comparing the middle element with the ends we can decide which side is **sorted**; when equality with the boundaries occurs we shrink the ambiguous side by one, preserving correctness.

## Optimal Approach

Use **binary search** with extra handling for duplicates: identify the sorted half, narrow the search range, and when nums[left]==nums[mid]==nums[right] increment left and decrement right to skip duplicates.

## Step-by-Step Algorithm

1. Initialize left=0, right=len(nums)-1.
2. While left <= right: compute mid=(left+right)//2; if nums[mid]==target return True.
3. If nums[left] < nums[mid]: left half is strictly increasing; check if target lies in [nums[left], nums[mid]) to move right=mid-1 else left=mid+1.
4. Else if nums[left] > nums[mid]: right half is increasing; check if target lies in (nums[mid], nums[right]] to move left=mid+1 else right=mid-1.
5. Else (nums[left]==nums[mid]): increment left to skip duplicate.

## Dry Run

- nums=[2,5,6,0,0,1,2], target=0
- left=0,right=6,mid=3 -> nums[mid]=0 matches target -> return True

---

## Code

```python
class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return True
            # If left part is sorted
            if nums[left] < nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            # If right part is sorted
            elif nums[left] > nums[mid]:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                # nums[left] == nums[mid], cannot decide, shrink left
                left += 1
        return False
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n) in worst case, O(log n) average` | Duplicates can force linear shrinking when nums[left]==nums[mid]==nums[right] |
| **Space** | `O(1)` | Only a few pointers are used |

## Edge Cases

- All elements are the same
- Target not present
- Array not actually rotated (pivot at 0)
- Small array length 1

---

## Interview Tips

- Mention that duplicates break the strict ordering guarantee, so we may need to fall back to linear progress in worst case.
- Explain how to detect the sorted half by comparing nums[left] and nums[mid].
- State the worst‑case complexity and why it degrades to O(n).
- Clarify that the algorithm still uses O(1) extra space.

## Follow-up Questions

- How would you modify the algorithm to return the index of the target?
- Can you achieve true O(log n) time if duplicates are limited?
- What if the array could be rotated multiple times (i.e., not a single pivot)?

## Key Takeaways

- When a sorted array is **rotated**, one half remains sorted – use that to guide binary search.
- With **duplicates**, the equality case may require shrinking the search window linearly.
- Always handle the edge case where left, mid, and right values are equal.

## Related Problems

- Search in Rotated Sorted Array
- Find Minimum in Rotated Sorted Array II
- Binary Search
- Search a 2D Matrix II

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
