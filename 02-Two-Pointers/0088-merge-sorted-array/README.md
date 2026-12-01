# 88. Merge Sorted Array

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/merge-sorted-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given two integer arrays `nums1` and `nums2`, sorted in **non-decreasing order**, and two integers `m` and `n`, representing the number of elements in `nums1` and `nums2` respectively.

**Merge** `nums1` and `nums2` into a single array sorted in **non-decreasing order**.

The final sorted array should not be returned by the function, but instead be stored inside the array `nums1`. To accommodate this, `nums1` has a length of `m + n`, where the first `m` elements denote the elements that should be merged, and the last `n` elements are set to `0` and should be ignored. `nums2` has a length of `n`.

 

**Example 1:**

```
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]
Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.
```

**Example 2:**

```
Input: nums1 = [1], m = 1, nums2 = [], n = 0
Output: [1]
Explanation: The arrays we are merging are [1] and [].
The result of the merge is [1].
```

**Example 3:**

```
Input: nums1 = [0], m = 0, nums2 = [1], n = 1
Output: [1]
Explanation: The arrays we are merging are [] and [1].
The result of the merge is [1].
Note that because m = 0, there are no elements in nums1. The 0 is only there to ensure the merge result can fit in nums1.
```

 

**Constraints:**

	- `nums1.length == m + n`

	- `nums2.length == n`

	- `0 <= m, n <= 200`

	- `1 <= m + n <= 200`

	- `-10^9 <= nums1[i], nums2[j] <= 10^9`

 

**Follow up: **Can you come up with an algorithm that runs in `O(m + n)` time?

---

## Brute Force

Copy both arrays into a new list, sort it, and copy back to nums1; time O((m+n)log(m+n)), space O(m+n)

## Intuition

By filling **nums1** from the back, we can place the largest remaining element without overwriting unprocessed values, so we only need a single pass with two pointers moving backwards.

## Optimal Approach

Use the **two‑pointer** technique starting at the ends of the valid portions of nums1 and nums2, writing the larger element to the end of nums1.

## Step-by-Step Algorithm

1. Initialize three indices: i=m-1 (last valid in nums1), j=n-1 (last in nums2), and k=m+n-1 (last position in nums1).
2. While i>=0 and j>=0, compare nums1[i] and nums2[j]; place the larger at nums1[k] and decrement the corresponding pointer and k.
3. If any elements remain in nums2 (j>=0), copy them into nums1[0..j].
4. No need to copy remaining nums1 elements because they are already in place.

## Dry Run

- nums1=[1,2,3,0,0,0], m=3; nums2=[2,5,6], n=3
- i=2 (3), j=2 (6), k=5 → 6>3, set nums1[5]=6, j=1, k=4
- i=2 (3), j=1 (5), k=4 → 5>3, set nums1[4]=5, j=0, k=3
- i=2 (3), j=0 (2), k=3 → 3>2, set nums1[3]=3, i=1, k=2
- i=1 (2), j=0 (2), k=2 → 2>=2, set nums1[2]=2, i=0, k=1
- i=0 (1), j=0 (2), k=1 → 2>1, set nums1[1]=2, j=-1, k=0
- j<0 stop, final nums1=[1,2,2,3,5,6]

---

## Code

```python
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """Merge nums2 into nums1 in-place.
        Args:
            nums1: List with length m+n, first m elements are valid.
            m: Number of valid elements in nums1.
            nums2: List of length n.
            n: Number of elements in nums2.
        """
        i, j, k = m - 1, n - 1, m + n - 1
        # Fill nums1 from the back
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1
        # If any elements remain in nums2, copy them
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1
        # Remaining nums1 elements are already in place
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(m+n)` | Each element is processed at most once. |
| **Space** | `O(1)` | Only a few index variables are used; the merge is in‑place. |

## Edge Cases

- m=0 (nums1 empty)
- n=0 (nums2 empty)
- All elements of nums2 smaller than nums1
- All elements of nums2 larger than nums1

---

## Interview Tips

- State the in‑place requirement and why we fill from the back to avoid overwriting.
- Mention handling of edge cases like empty arrays before the main loop.
- Explain that the algorithm is linear because each pointer moves only forward/backward once.

## Follow-up Questions

- Can you modify the algorithm to merge when both arrays are stored in separate buffers?
- What if the arrays are sorted in decreasing order?
- How would you merge k sorted arrays efficiently?

## Key Takeaways

- **Two‑pointer** from the end enables in‑place merging without extra space.
- When overwriting is a concern, process from the back of the destination array.
- Linear time merging is possible when both inputs are already sorted.

## Related Problems

- Merge Sorted Array (LeetCode 88)
- Intersection of Two Arrays II
- Sorted Squares
- Remove Duplicates from Sorted Array

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
