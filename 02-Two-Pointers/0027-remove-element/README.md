# 27. Remove Element

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-element/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in `nums` **in-place**. The order of the elements may be changed. Then return the number of elements in `nums` which are not equal to `val`.

Consider the number of elements in `nums` which are not equal to `val` be `k`, to get accepted, you need to do the following things:

	- Change the array `nums` such that the first `k` elements of `nums` contain the elements which are not equal to `val`. The remaining elements of `nums` are not important as well as the size of `nums`.

	- Return `k`.

**Custom Judge:**

The judge will test your solution with the following code:

```
int[] nums = [...]; // Input array
int val = ...; // Value to remove
int[] expectedNums = [...]; // The expected answer with correct length.
                            // It is sorted with no values equaling val.

int k = removeElement(nums, val); // Calls your implementation

assert k == expectedNums.length;
sort(nums, 0, k); // Sort the first k elements of nums
for (int i = 0; i < actualLength; i++) {
    assert nums[i] == expectedNums[i];
}
```

If all assertions pass, then your solution will be **accepted**.

 

**Example 1:**

```
Input: nums = [3,2,2,3], val = 3
Output: 2, nums = [2,2,_,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 2.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Example 2:**

```
Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of nums containing 0, 0, 1, 3, and 4.
Note that the five elements can be returned in any order.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

 

**Constraints:**

	- `0 <= nums.length <= 100`

	- `0 <= nums[i] <= 50`

	- `0 <= val <= 100`

---

## Brute Force

Iterate through the array and build a new list containing only elements not equal to val, then copy back; O(n) time and O(n) extra space.

## Intuition

By keeping a **write pointer** at the start of the array and scanning with a **read pointer**, we can overwrite unwanted values with good ones in a single pass, achieving O(1) extra space.

## Optimal Approach

Use the **two‑pointer** technique: one pointer reads each element, the other writes the next valid element.

## Step-by-Step Algorithm

1. Initialize **write = 0**.
2. Loop **read** from 0 to len(nums)-1:
3. If nums[read] != val, assign nums[write] = nums[read] and increment **write**.
4. After the loop, **write** is the new length k; return k.

## Dry Run

- nums=[3,2,2,3], val=3: write=0
- read=0, nums[0]=3 ==val → skip
- read=1, nums[1]=2 !=val → nums[0]=2, write=1
- read=2, nums[2]=2 !=val → nums[1]=2, write=2
- read=3, nums[3]=3 ==val → skip
- End loop, return k=2, array starts with [2,2]

---

## Code

```python
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        write = 0
        for read in range(len(nums)):
            if nums[read] != val:
                nums[write] = nums[read]
                write += 1
        return write
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is inspected at most once. |
| **Space** | `O(1)` | Only a couple of integer variables are used regardless of input size. |

## Edge Cases

- Empty array
- All elements equal to val
- No element equals val
- Array of length 1

---

## Interview Tips

- Clarify that order does not need to be preserved, allowing in‑place overwrite.
- Mention that the two‑pointer method works for any in‑place filter problem.
- State the time/space trade‑off and why O(1) extra space is required by the problem.

## Follow-up Questions

- Can you solve it without preserving order to possibly reduce swaps?
- How would you modify the solution if you needed to return the modified array itself?
- What if the array is read‑only?

## Key Takeaways

- **Two Pointers** is ideal for in‑place array transformations.
- A **write pointer** can compact valid elements while discarding unwanted ones.
- In‑place algorithms often trade a little element movement for O(1) extra space.

## Related Problems

- Remove Duplicates from Sorted Array
- Move Zeroes
- Sort Colors
- Partition Array According to Pivot

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
