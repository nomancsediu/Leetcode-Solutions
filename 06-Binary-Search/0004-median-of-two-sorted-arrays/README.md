# 4. Median of Two Sorted Arrays

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Binary Search |
| **Pattern** | Binary Search on Partition |
| **LeetCode** | [Open problem](https://leetcode.com/problems/median-of-two-sorted-arrays/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two sorted arrays `nums1` and `nums2` of size `m` and `n` respectively, return **the median** of the two sorted arrays.

The overall run time complexity should be `O(log (m+n))`.

 

**Example 1:**

```
Input: nums1 = [1,3], nums2 = [2]
Output: 2.00000
Explanation: merged array = [1,2,3] and median is 2.
```

**Example 2:**

```
Input: nums1 = [1,2], nums2 = [3,4]
Output: 2.50000
Explanation: merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5.
```

 

**Constraints:**

	- `nums1.length == m`

	- `nums2.length == n`

	- `0 <= m <= 1000`

	- `0 <= n <= 1000`

	- `1 <= m + n <= 2000`

	- `-10^6 <= nums1[i], nums2[i] <= 10^6`

---

## Brute Force

Merge both arrays and take the middle element(s); O(m+n) time and O(m+n) space.

## Intuition

We can view the median as a partition of the combined sorted array into left and right halves of equal size. By binary searching the cut position in the smaller array we can guarantee the left side contains all elements ≤ right side, giving the median directly.

## Optimal Approach

Use **binary search** on the shorter array to find a partition where max(left) ≤ min(right) on both sides.

## Step-by-Step Algorithm

1. **Ensure nums1 is the shorter array**; swap if necessary.
2. Set low=0, high=m (length of nums1).
3. While low ≤ high, compute partition i = (low+high)//2 for nums1 and j = (m+n+1)//2 - i for nums2.
4. Determine left_max and right_min using sentinel values (‑inf, +inf) when i or j is at a boundary.
5. If left_max1 ≤ right_min2 and left_max2 ≤ right_min1, compute median from the max of left sides and min of right sides.
6. Otherwise adjust binary search: if left_max1 > right_min2, move high = i‑1; else low = i+1.

## Dry Run

- nums1=[1,3], nums2=[2]; m=2,n=1; swap so nums1 is shorter (now nums1=[2], nums2=[1,3]).
- low=0,high=1, total_left=(2+1+1)//2=2.
- Iter1: i=0, j=2. left_max1=-inf, right_min1=2; left_max2=3, right_min2=+inf. left_max2>right_min1 → low=1.
- Iter2: i=1, j=1. left_max1=2, right_min1=+inf; left_max2=1, right_min2=3. Condition satisfied.
- Even total length=3 → median = max(left_max1,left_max2)=2.

---

## Code

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Ensure nums1 is the shorter array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        low, high = 0, m
        half_len = (m + n + 1) // 2
        while low <= high:
            i = (low + high) // 2  # partition in nums1
            j = half_len - i       # partition in nums2
            # Edge values using sentinel infinities
            left_max1 = float('-inf') if i == 0 else nums1[i - 1]
            right_min1 = float('inf') if i == m else nums1[i]
            left_max2 = float('-inf') if j == 0 else nums2[j - 1]
            right_min2 = float('inf') if j == n else nums2[j]
            # Check if correct partition
            if left_max1 <= right_min2 and left_max2 <= right_min1:
                if (m + n) % 2 == 1:
                    return max(left_max1, left_max2)
                else:
                    return (max(left_max1, left_max2) + min(right_min1, right_min2)) / 2.0
            elif left_max1 > right_min2:
                high = i - 1  # move partition left
            else:
                low = i + 1   # move partition right
        # Should never reach here if input constraints are satisfied
        raise ValueError("Input arrays are not sorted or invalid.")
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log(min(m,n)))` | Binary search runs on the smaller array. |
| **Space** | `O(1)` | Only a constant number of variables are used. |

## Edge Cases

- One array empty.
- Arrays of very different lengths.
- All elements of one array smaller than the other.
- Even total length vs odd total length.

---

## Interview Tips

- State the problem as finding a partition that splits the combined array into two halves.
- Explain why you always binary search the shorter array to keep O(log min(m,n)).
- Use sentinel values (‑inf, +inf) to simplify boundary checks.
- Mention handling of odd vs even total length when computing the median.

## Follow-up Questions

- How would you adapt the solution if the arrays were stored in external memory and you could only read sequentially?
- Can you find the k-th smallest element in two sorted arrays using the same idea?
- What if the arrays were linked lists instead of random‑access arrays?

## Key Takeaways

- **Binary search on answer space** can turn a linear merge into logarithmic time.
- When dealing with two sorted structures, think of a **virtual partition** that balances both sides.
- Always operate on the smaller input to guarantee the logarithmic bound.

## Related Problems

- Kth Smallest Element in Two Sorted Arrays
- Find Median from Data Stream
- Search a 2D Matrix II
- Two Sum - Input array is sorted

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
