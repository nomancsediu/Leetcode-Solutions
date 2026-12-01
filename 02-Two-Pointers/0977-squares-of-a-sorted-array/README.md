# 977. Squares of a Sorted Array

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/squares-of-a-sorted-array/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an integer array `nums` sorted in **non-decreasing** order, return an array of **the squares of each number** sorted in non-decreasing order.

 

**Example 1:**

```
Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
Explanation: After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].
```

**Example 2:**

```
Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121]
```

 

**Constraints:**

	- `1 <= nums.length <= 10^4`

	- `-10^4 <= nums[i] <= 10^4`

	- `nums` is sorted in **non-decreasing** order.

 

**Follow up:** Squaring each element and sorting the new array is very trivial, could you find an `O(n)` solution using a different approach?

---

## Brute Force

Square each element then sort the resulting array, which costs O(n log n) time.

## Intuition

Because the original array is sorted by absolute value from the ends, the largest square will come from either the leftmost negative or the rightmost positive element. By comparing these two extremes we can place the biggest square at the end of the result array and move pointers inward.

## Optimal Approach

Use **two pointers** starting at the beginning and end of the input array, fill a new array from the back with the larger square each step.

## Step-by-Step Algorithm

1. Initialize left pointer at 0 and right pointer at len(nums)-1.
2. Create an output array of the same length.
3. Iterate i from the last index down to 0:
4. Compare abs(nums[left]) and abs(nums[right]); square the larger absolute value and store it at output[i].
5. Move the corresponding pointer inward (left++ if left side used, else right--).

## Dry Run

- nums = [-4,-1,0,3,10]; left=0,right=4, output=[_,_,_,_,_]
- i=4: | -4 | =4, |10|=10 → choose 10, output[4]=100, right=3
- i=3: | -4 | =4, |3|=3 → choose -4, output[3]=16, left=1
- i=2: | -1 | =1, |3|=3 → choose 3, output[2]=9, right=2
- i=1: | -1 | =1, |0|=0 → choose -1, output[1]=1, left=2
- i=0: only 0 left, output[0]=0

---

## Code

```python
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [0] * n
        left, right = 0, n - 1
        # Fill result from the end with the largest squares
        for i in range(n - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                result[i] = nums[left] * nums[left]
                left += 1
            else:
                result[i] = nums[right] * nums[right]
                right -= 1
        return result
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is processed exactly once. |
| **Space** | `O(1)` | We use only a few pointers and modify the output array in place (ignoring the output itself). |

## Edge Cases

- All non‑negative numbers
- All non‑positive numbers
- Array of length 1
- Zeros mixed with positives/negatives

---

## Interview Tips

- Mention that sorting after squaring is unnecessary because the input order gives us enough information.
- Explain why the largest square must be at one of the two ends.
- Clarify the pointer movement direction and why we fill the result from the back.

## Follow-up Questions

- Can you do it in-place without extra array?
- How would you handle a stream of numbers where you cannot store the whole input?

## Key Takeaways

- **Two‑pointer** technique works well on sorted arrays when you need to compare extremes.
- When the operation (squaring) is monotonic on absolute values, you can avoid extra sorting.
- Filling the result from the back avoids shifting elements.

## Related Problems

- Two Sum II - Input array is sorted
- Merge Sorted Array
- Sorted Squares of a Sorted Array (variant)
- Container With Most Water

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
