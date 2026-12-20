# 35. Search Insert Position

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/search-insert-position/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

 

**Example 1:**

```
Input: nums = [1,3,5,6], target = 5
Output: 2
```

**Example 2:**

```
Input: nums = [1,3,5,6], target = 2
Output: 1
```

**Example 3:**

```
Input: nums = [1,3,5,6], target = 7
Output: 4
```

 

**Constraints:**

	- `1 <= nums.length <= 10^4`

	- `-10^4 <= nums[i] <= 10^4`

	- `nums` contains **distinct** values sorted in **ascending** order.

	- `-10^4 <= target <= 10^4`

---

## Brute Force

Linearly scan the array until you find the target or a larger element, which takes O(n) time.

## Intuition

Because the array is sorted, you can repeatedly discard half of the remaining elements. **Binary search** narrows the interval until the low pointer lands at the correct insertion index, whether the target exists or not.

## Optimal Approach

Use **binary search** on the sorted array, maintaining low and high pointers and updating them based on comparisons with the middle element.

## Step-by-Step Algorithm

1. Initialize low = 0 and high = len(nums) - 1.
2. While low <= high, compute mid = (low + high) // 2.
3. If nums[mid] == target, return mid; if nums[mid] < target, move low to mid + 1; else move high to mid - 1.
4. When the loop ends, low is the smallest index where target could be inserted, so return low.

## Dry Run

- nums=[1,3,5,6], target=2: low=0,high=3,mid=1->nums[1]=3>2 so high=0
- low=0,high=0,mid=0->nums[0]=1<2 so low=1
- Loop ends, low=1 is returned, correct insertion index.

---

## Code

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        # low is the insertion point
        return low
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the search interval. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Target smaller than the first element
- Target larger than the last element
- Array of length 1
- Target exactly matches an element

---

## Interview Tips

- State that the array is sorted and distinct, which justifies binary search.
- Explain why low ends up at the insertion point after the loop.
- Mention handling of edge cases like target outside the range.
- If asked, discuss alternative implementations using Python's bisect module.

## Follow-up Questions

- Can you implement this without using a loop (recursive binary search)?
- How would you modify the solution if duplicates were allowed?
- What is the time complexity if the input were a linked list instead of an array?

## Key Takeaways

- **Binary search** gives O(log n) search on sorted data.
- When the target is absent, the **low pointer** after the loop indicates the correct insertion index.
- Maintain clear loop invariants to avoid off‑by‑one errors.

## Related Problems

- Search Insert Position (LeetCode 35)
- Find First and Last Position of Element in Sorted Array
- Binary Search (LeetCode 704)
- Search in Rotated Sorted Array

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
