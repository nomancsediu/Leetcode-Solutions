# 34. Find First and Last Position of Element in Sorted Array

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array of integers `nums` sorted in non-decreasing order, find the starting and ending position of a given `target` value.

If `target` is not found in the array, return `[-1, -1]`.

You must write an algorithm with `O(log n)` runtime complexity.

 

**Example 1:**

```
Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
```
**Example 2:**

```
Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]
```
**Example 3:**

```
Input: nums = [], target = 0
Output: [-1,-1]
```

 

**Constraints:**

	- `0 <= nums.length <= 10^5`

	- `-10^9 <= nums[i] <= 10^9`

	- `nums` is a non-decreasing array.

	- `-10^9 <= target <= 10^9`

---

## Brute Force

Scan the array linearly to find the first and last occurrence, O(n) time.

## Intuition

Because the array is sorted, the target forms a contiguous block. **Binary search** can locate the boundaries of this block in logarithmic time by repeatedly halving the search space.

## Optimal Approach

Use **binary search** twice: once to find the leftmost index where target appears and once to find the rightmost index. Both searches run in O(log n).

## Step-by-Step Algorithm

1. Initialize low=0, high=n-1 for the leftmost search.
2. While low<=high, compute mid=(low+high)//2. If nums[mid] < target, move low=mid+1; else move high=mid-1.
3. After the loop, low is the candidate left index; verify nums[low]==target else target not present.
4. Repeat a similar binary search for the rightmost index, this time moving low=mid+1 when nums[mid] <= target and high=mid-1 otherwise, then use high as the candidate right index.

## Dry Run

- nums=[5,7,7,8,8,10], target=8
- Left search: low=0,high=5,mid=2->nums[2]=7<8 => low=3
- mid=4->nums[4]=8>=8 => high=3
- mid=3->nums[3]=8>=8 => high=2, loop ends, left=low=3
- Right search: low=0,high=5,mid=2->7<=8 => low=3
- mid=4->8<=8 => low=5
- mid=5->10>8 => high=4, loop ends, right=high=4
- Result=[3,4]

---

## Code

```python
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def find_left() -> int:
            low, high = 0, len(nums) - 1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
            # low is the first index >= target
            return low
        def find_right() -> int:
            low, high = 0, len(nums) - 1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] <= target:
                    low = mid + 1
                else:
                    high = mid - 1
            # high is the last index <= target
            return high
        left = find_left()
        right = find_right()
        # verify target exists within bounds
        if left <= right and left < len(nums) and nums[left] == target and nums[right] == target:
            return [left, right]
        return [-1, -1]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each binary search halves the interval, giving logarithmic steps. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Empty array
- Target smaller than all elements
- Target larger than all elements
- All elements equal to target
- Single-element array

---

## Interview Tips

- Clarify that the array is sorted and duplicates are allowed.
- Explain why two separate binary searches are needed for left and right bounds.
- Mention handling of out‑of‑range indices after the searches.
- State the overall time and space complexity explicitly.

## Follow-up Questions

- Can you modify the solution to return the count of target occurrences?
- How would you adapt the algorithm if the array were rotated?
- What if you needed to find the first element greater than or equal to target?

## Key Takeaways

- **Binary search** can be tweaked to find extreme positions by adjusting the comparison and move direction.
- When searching for boundaries, use **low** as the candidate for leftmost and **high** for rightmost after the loop.
- Always verify the candidate index to avoid false positives when the target is absent.

## Related Problems

- Search Insert Position
- Find Minimum in Rotated Sorted Array
- Find Peak Element
- Find First Bad Version

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
