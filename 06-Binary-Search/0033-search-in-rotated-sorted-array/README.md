# 33. Search in Rotated Sorted Array

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Modified Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/search-in-rotated-sorted-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

There is an integer array `nums` sorted in ascending order (with **distinct** values).

Prior to being passed to your function, `nums` is **possibly left rotated** at an unknown index `k` (`1 <= k < nums.length`) such that the resulting array is `[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]` (**0-indexed**). For example, `[0,1,2,4,5,6,7]` might be left rotated by `3` indices and become `[4,5,6,7,0,1,2]`.

Given the array `nums` **after** the possible rotation and an integer `target`, return the index of `target` if it is in `nums`, or `-1` if it is not in `nums`.

You must write an algorithm with `O(log n)` runtime complexity.

 

**Example 1:**

```
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
```
**Example 2:**

```
Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
```
**Example 3:**

```
Input: nums = [1], target = 0
Output: -1
```

 

**Constraints:**

	- `1 <= nums.length <= 5000`

	- `-10^4 <= nums[i] <= 10^4`

	- All values of `nums` are **unique**.

	- `nums` is an ascending array that is possibly rotated.

	- `-10^4 <= target <= 10^4`

---

## Brute Force

Scan the array linearly and compare each element to target, O(n) time

## Intuition

Because the array is a sorted sequence that has been rotated, at least one half of any sub‑array is still sorted. By checking which half is sorted we can decide which side may contain the target and discard the other half, achieving logarithmic search.

## Optimal Approach

Use **binary search** but adapt the comparison based on which side of the current window is ordered. This keeps the runtime at **O(log n)** while using only constant extra space.

## Step-by-Step Algorithm

1. Initialize low = 0 and high = len(nums) - 1.
2. While low <= high, compute mid = (low + high) // 2.
3. If nums[mid] == target, return mid.
4. Determine whether the left half [low,mid] is sorted: if nums[low] <= nums[mid]. If it is sorted and target lies within this range, move high = mid - 1; otherwise low = mid + 1. If the left half is not sorted, then the right half is sorted; apply the symmetric check and adjust low/high accordingly.
5. If the loop ends without finding target, return -1.

## Dry Run

- nums=[4,5,6,7,0,1,2], target=0
- low=0,high=6,mid=3 -> nums[3]=7 !=0
- Left side [0,3] is sorted (4<=7). target 0 not in [4,7] → low=mid+1=4
- low=4,high=6,mid=5 -> nums[5]=1 !=0
- Left side [4,5] not sorted, so right side [5,6] is sorted (1<=2). target 0 not in [1,2] → high=mid-1=4
- low=4,high=4,mid=4 -> nums[4]=0 matches → return 4

---

## Code

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            # Determine which half is sorted
            if nums[low] <= nums[mid]:  # left half is sorted
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1
            else:  # right half is sorted
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1
        return -1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the search interval |
| **Space** | `O(1)` | Only a few integer variables are used |

## Edge Cases

- Array not rotated (already sorted)
- Target is the first or last element
- Single‑element array
- All elements greater or smaller than target

---

## Interview Tips

- State the invariant that one half of the current interval is always sorted
- Explain how you decide which half to discard based on target's relation to the sorted half
- Mention handling of duplicates is not needed because values are distinct
- Confirm edge cases like empty array (though constraints guarantee length ≥1)

## Follow-up Questions

- How would you modify the algorithm if duplicates were allowed?
- Can you find the rotation index (pivot) in O(log n) separately?
- What if you needed to search in a right‑rotated array?

## Key Takeaways

- When a sorted array is rotated, **one side of any sub‑array remains sorted**
- Use **binary search** with conditional logic instead of a plain comparison
- Maintaining **O(1) space** is easy by using index pointers

## Related Problems

- Search in Rotated Sorted Array II
- Find Minimum in Rotated Sorted Array
- Find Peak Element
- Binary Search

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
