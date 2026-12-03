# 80. Remove Duplicates from Sorted Array II

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an integer array `nums` sorted in **non-decreasing order**, remove some duplicates **in-place** such that each unique element appears **at most twice**. The **relative order** of the elements should be kept the **same**.

Since it is impossible to change the length of the array in some languages, you must instead have the result be placed in the **first part** of the array `nums`. More formally, if there are `k` elements after removing the duplicates, then the first `k` elements of `nums` should hold the final result. It does not matter what you leave beyond the first `k` elements.

Return `k` after placing the final result in the first `k` slots of `nums`.

Do **not** allocate extra space for another array. You must do this by **modifying the input array in-place** with O(1) extra memory.

**Custom Judge:**

The judge will test your solution with the following code:

```
int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
```

If all assertions pass, then your solution will be **accepted**.

 

**Example 1:**

```
Input: nums = [1,1,1,2,2,3]
Output: 5, nums = [1,1,2,2,3,_]
Explanation: Your function should return k = 5, with the first five elements of nums being 1, 1, 2, 2 and 3 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Example 2:**

```
Input: nums = [0,0,1,1,1,1,2,3,3]
Output: 7, nums = [0,0,1,1,2,3,3,_,_]
Explanation: Your function should return k = 7, with the first seven elements of nums being 0, 0, 1, 1, 2, 3 and 3 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

 

**Constraints:**

	- `1 <= nums.length <= 3 * 10^4`

	- `-10^4 <= nums[i] <= 10^4`

	- `nums` is sorted in **non-decreasing** order.

---

## Brute Force

Iterate through the array and for each element count its occurrences, then copy allowed elements to a new list; O(n) time but O(n) extra space.

## Intuition

Because the array is sorted, duplicates appear consecutively. By keeping a **write pointer** that only moves forward when the current element is allowed (at most two copies), we can overwrite excess duplicates in‑place.

## Optimal Approach

Use the **two‑pointer** technique: one pointer reads each element, the other writes the next valid element back into the array.

## Step-by-Step Algorithm

1. Initialize write index = 0.
2. Iterate read index from 0 to len(nums)-1.
3. If write index < 2, always copy nums[read] to nums[write] and increment write (first two elements are always kept).
4. Otherwise, compare nums[read] with nums[write‑2]; if they differ, copy nums[read] to nums[write] and increment write (ensures at most two of each value).
5. After the loop, write index is the new length k.

## Dry Run

- Input [1,1,1,2,2,3]
- write=0, read=0 → write<2, copy 1, write=1
- read=1 → write<2, copy 1, write=2
- read=2 → nums[read]=1, nums[write-2]=1 (equal) → skip
- read=3 → nums[read]=2, nums[write-2]=1 (diff) → copy 2, write=3
- read=4 → nums[read]=2, nums[write-2]=2 (equal) → skip
- read=5 → nums[read]=3, nums[write-2]=2 (diff) → copy 3, write=4
- Result length k=4, array [1,1,2,3,…]

---

## Code

```python
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        write = 0
        for read in range(len(nums)):
            # Keep first two elements or any element that differs from the element two spots before
            if write < 2 or nums[read] != nums[write - 2]:
                nums[write] = nums[read]
                write += 1
        return write
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is visited once. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Array length 1 or 2 (all elements kept)
- All elements identical
- No duplicates at all

---

## Interview Tips

- State that the array is sorted, which lets us compare with the element two positions behind
- Explain why checking nums[read] != nums[write-2] guarantees at most two occurrences
- Mention that the first two elements are always safe to keep
- Clarify that the algorithm works in-place with O(1) extra memory

## Follow-up Questions

- How would you modify the solution to allow at most k duplicates?
- Can you solve it without using the write‑2 comparison, e.g., by counting occurrences?
- What if the array were not sorted?

## Key Takeaways

- **Two pointers** (read/write) are ideal for in‑place array transformations on sorted data
- Comparing with the element **k positions behind** enforces a maximum of k duplicates
- When the constraint is small (k=2), a simple constant‑time check suffices

## Related Problems

- Remove Duplicates from Sorted Array
- Remove All Adjacent Duplicates in String
- Sorted Squares
- Increasing Triplet Subsequence

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
