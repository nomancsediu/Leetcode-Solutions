# 167. Two Sum II - Input Array Is Sorted

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given a **1-indexed** array of integers `numbers` that is already **sorted in non-decreasing order**.

Find **two** numbers such that they add up to a specific `target` number. Let these two numbers be `numbers[index1]` and `numbers[index2]` where `1 <= index1 < index2 <= numbers.length`.

Return the indices of the two numbers `index1` and `index2` as an integer array `[index1, index2]` of length 2.

The tests are generated such that there is **exactly one solution**. You **may not** use the same element twice.

Your solution must use only constant extra space.

 

**Example 1:**

```
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2. We return [1, 2].
```

**Example 2:**

```
Input: numbers = [2,3,4], target = 6
Output: [1,3]
Explanation: The sum of 2 and 4 is 6. Therefore index1 = 1, index2 = 3. We return [1, 3].
```

**Example 3:**

```
Input: numbers = [-1,0], target = -1
Output: [1,2]
Explanation: The sum of -1 and 0 is -1. Therefore index1 = 1, index2 = 2. We return [1, 2].
```

 

**Constraints:**

	- `2 <= numbers.length <= 3 * 10^4`

	- `-1000 <= numbers[i] <= 1000`

	- `numbers` is sorted in **non-decreasing order**.

	- `-1000 <= target <= 1000`

	- The tests are generated such that there is **exactly one solution**.

---

## Brute Force

Check every pair with two nested loops, which costs O(n^2) time.

## Intuition

Because the array is sorted, moving a left pointer forward increases the sum while moving a right pointer backward decreases it; thus we can converge to the target without trying all pairs.

## Optimal Approach

Use the **two‑pointer** technique: start one pointer at the beginning and one at the end of the array and adjust them based on the current sum.

## Step-by-Step Algorithm

1. Initialize left = 0 and right = len(numbers) - 1.
2. Compute current_sum = numbers[left] + numbers[right].
3. If current_sum equals target, return [left+1, right+1] (convert to 1‑indexed).
4. If current_sum < target, increment left to increase the sum.
5. If current_sum > target, decrement right to decrease the sum.
6. Repeat until the pair is found (guaranteed by problem constraints).

## Dry Run

- numbers=[2,7,11,15], target=9; left=0,right=3 -> sum=17>9 so right-- to 2
- left=0,right=2 -> sum=13>9 so right-- to 1
- left=0,right=1 -> sum=9==target, return [1,2]

---

## Code

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            cur = numbers[left] + numbers[right]
            if cur == target:
                # convert to 1‑indexed result
                return [left + 1, right + 1]
            elif cur < target:
                left += 1  # need a larger sum
            else:
                right -= 1  # need a smaller sum
        # The problem guarantees exactly one solution, so we never reach here
        return []
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each pointer moves at most n steps, so total operations are linear. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Array with negative numbers
- Minimum length array (size 2)
- Target equal to sum of first and last elements

---

## Interview Tips

- Mention that the sorted property enables the two‑pointer approach and guarantees O(1) extra space.
- Explain why we can safely move only one pointer at a time based on the comparison with target.
- State that the solution is unique, so we can stop as soon as we find a match.

## Follow-up Questions

- How would you solve it if the array were not sorted?
- Can you adapt the solution to return all pairs that sum to target?
- What if you needed to handle multiple queries on the same array?

## Key Takeaways

- **Two Pointers** work well on sorted arrays for sum/target problems.
- Adjust pointers monotonically based on comparison with the target.
- Constant extra space is achieved by using indices only.

## Related Problems

- Two Sum
- 3Sum
- 4Sum II
- Two Sum III - Data structure design

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
