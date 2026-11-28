# 152. Maximum Product Subarray

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Array and Hashing |
| **Pattern** | Dynamic Programming (tracking max and min) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/maximum-product-subarray/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an integer array `nums`, find a subarray that has the largest product, and return the product.

The test cases are generated so that the answer will fit in a **32-bit** integer.

**Note** that the product of an array with a single element is the value of that element.

 

**​​​​​​​Example 1:**

```
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.
```

**Example 2:**

```
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
```

 

**Constraints:**

	- `1 <= nums.length <= 2 * 10^4`

	- `-10 <= nums[i] <= 10`

	- The product of any subarray of `nums` is **guaranteed** to fit in a **32-bit** integer.

---

## Brute Force

Check every possible subarray and compute its product, which is O(n^2) time and O(1) extra space.

## Intuition

Because a negative number flips the sign of a product, the **maximum** product at position i can come from either the previous maximum multiplied by nums[i] or the previous minimum multiplied by nums[i]. Keeping both lets us handle sign changes efficiently.

## Optimal Approach

We use **dynamic programming** with two rolling variables: the maximum product ending at the current index and the minimum product ending at the current index.

## Step-by-Step Algorithm

1. Initialize max_prod, min_prod, and answer with the first element of the array.
2. Iterate through the array from the second element onward.
3. If the current number is negative, swap max_prod and min_prod because their roles will reverse.
4. Update max_prod = max(current number, max_prod * current number) and min_prod = min(current number, min_prod * current number).
5. Update answer = max(answer, max_prod).

## Dry Run

- nums = [2,3,-2,4]
- Start: max_prod = min_prod = ans = 2
- i=1, val=3: not negative, max_prod = max(3,2*3)=6, min_prod = min(3,2*3)=3, ans=6
- i=2, val=-2: negative → swap → max_prod=3, min_prod=6; max_prod = max(-2,3*(-2))=-2, min_prod = min(-2,6*(-2))=-12, ans stays 6
- i=3, val=4: not negative, max_prod = max(4,-2*4)=4, min_prod = min(4,-12*4)=-48, ans = max(6,4)=6

---

## Code

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Initialize the max, min product ending at the first element
        max_prod = min_prod = ans = nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            # If n is negative, max and min swap roles
            if n < 0:
                max_prod, min_prod = min_prod, max_prod
            # Compute new max and min products ending at i
            max_prod = max(n, max_prod * n)
            min_prod = min(n, min_prod * n)
            # Update global answer
            ans = max(ans, max_prod)
        return ans
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | We scan the array once, doing O(1) work per element. |
| **Space** | `O(1)` | Only a few scalar variables are kept regardless of input size. |

## Edge Cases

- Array of length 1
- All zeros
- All negative numbers with odd count
- Large positive and negative values causing sign flips

---

## Interview Tips

- Mention why we need both max and min trackers because of sign changes.
- Explain handling of zero: it resets both trackers to zero, effectively starting a new subarray.
- Clarify that we update answer after processing each element, not only at the end.

## Follow-up Questions

- Can you modify the solution to also return the subarray indices?
- How would the algorithm change if we allowed empty subarray?
- What if numbers could be up to 10^5 and overflow is a concern?

## Key Takeaways

- Maintain **both maximum and minimum** products when signs can flip.
- A **single pass** DP with constant space often replaces O(n^2) brute force for subarray problems.
- Swapping variables on a negative input is a handy trick to avoid extra temporaries.

## Related Problems

- Maximum Subarray
- Product of Array Except Self
- Maximum Length of Subarray With Positive Product
- Longest Subarray With Positive Product

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
