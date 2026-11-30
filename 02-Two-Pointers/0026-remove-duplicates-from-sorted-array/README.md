# 26. Remove Duplicates from Sorted Array

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an integer array `nums` sorted in **non-decreasing order**. Let `k` be the number of distinct elements in `nums`.

Your task is to:

	- Modify `nums` **in-place** so that its first `k` elements contain each distinct value exactly once, in sorted order.

	- Return `k`.

Only the first `k` elements of `nums` are checked. The remaining elements can have any value, and you do not need to change the length of the array.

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
Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Example 2:**

```
Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

 

**Constraints:**

	- `1 <= nums.length <= 3 * 10^4`

	- `-100 <= nums[i] <= 100`

	- `nums` is sorted in **non-decreasing** order.

---

## Brute Force

Iterate through the array and for each element scan forward to find the next distinct value, copying it to the result array; this costs O(n^2) time because each element may be revisited many times.

## Intuition

Because the array is sorted, all duplicates appear consecutively. By maintaining a **slow pointer** at the position of the last unique element and a **fast pointer** that scans ahead, we can overwrite duplicates in‑place while only passing each element once.

## Optimal Approach

Use the **two‑pointer** technique: a slow index marks where the next unique value should be placed, and a fast index scans the array to find new distinct values.

## Step-by-Step Algorithm

1. Initialize **slow = 0** (the index of the first unique element).
2. Iterate **fast** from 1 to len(nums)-1.
3. If nums[fast] != nums[slow], increment **slow** and set nums[slow] = nums[fast] (found a new distinct value).
4. After the loop, return **slow+1** as the number of unique elements k.

## Dry Run

- nums = [0,0,1,1,2]
- slow=0, fast=1: nums[1]==nums[0] → no action
- fast=2: nums[2]=1 != nums[0]=0 → slow=1, nums[1]=1
- fast=3: nums[3]=1 == nums[1]=1 → no action
- fast=4: nums[4]=2 != nums[1]=1 → slow=2, nums[2]=2
- End loop, return slow+1 = 3; first three elements are [0,1,2]

---

## Code

```python
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Edge case: empty list (though constraints guarantee at least 1 element)
        if not nums:
            return 0
        # slow points to the last unique element's index
        slow = 0
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow] = nums[fast]
        # Number of unique elements is slow+1
        return slow + 1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is visited exactly once by the fast pointer. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Array of length 1
- All elements identical
- All elements distinct
- Negative numbers

---

## Interview Tips

- Clarify that the array is sorted, which guarantees duplicates are contiguous.
- Explain why in‑place overwriting works and that elements beyond k are irrelevant.
- Mention that the algorithm runs in linear time and constant extra space.
- If asked, discuss how to handle a read‑only array (would need O(n) extra space).

## Follow-up Questions

- How would you modify the solution if each element could appear at most twice?
- Can you generalize the approach to remove duplicates allowing at most k occurrences?
- What changes if the array is not sorted?

## Key Takeaways

- **Two‑pointer** scanning is ideal for problems on sorted arrays with contiguous groups.
- In‑place overwrite works when the output order matches the input order.
- Returning the new length while leaving the tail unspecified is a common LeetCode pattern.

## Related Problems

- Remove Duplicates from Sorted Array II
- Sorted Squares
- Move Zeroes
- Merge Sorted Array

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
