# 367. Valid Perfect Square

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/valid-perfect-square/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a positive integer num, return `true` if `num` is a perfect square or `false` otherwise.

A **perfect square** is an integer that is the square of an integer. In other words, it is the product of some integer with itself.

You must not use any built-in library function, such as `sqrt`.

 

**Example 1:**

```
Input: num = 16
Output: true
Explanation: We return true because 4 * 4 = 16 and 4 is an integer.
```

**Example 2:**

```
Input: num = 14
Output: false
Explanation: We return false because 3.742 * 3.742 = 14 and 3.742 is not an integer.
```

 

**Constraints:**

	- `1 <= num <= 2^31 - 1`

---

## Brute Force

Check each integer i from 1 up to num and see if i*i == num; O(sqrt(num)) time.

## Intuition

The square function is monotonic for non‑negative integers, so we can treat the problem as searching for a target value in a sorted array of squares. **Binary search** narrows the range by comparing the middle square with num, discarding half each step.

## Optimal Approach

Use **binary search** on the range [1, num] (or [0, num]) and compare mid*mid with the target, adjusting low/high accordingly.

## Step-by-Step Algorithm

1. **Initialize** low = 1, high = num.
2. **Loop** while low <= high:
3.   Compute mid = (low + high) // 2.
4.   Compute sq = mid * mid.
5.   If sq == num, return true.
6.   If sq < num, set low = mid + 1.
7.   Else set high = mid - 1.
8. If loop ends, return false.

## Dry Run

- num = 16, low=1, high=16
- mid=8, sq=64 > 16 → high=7
- mid=4, sq=16 == 16 → return true

---

## Code

```python
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # Edge case: 1 is a perfect square
        if num == 1:
            return True
        low, high = 1, num
        while low <= high:
            mid = (low + high) // 2
            sq = mid * mid
            if sq == num:
                return True
            elif sq < num:
                low = mid + 1
            else:
                high = mid - 1
        return False
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n)` | Each iteration halves the search interval. |
| **Space** | `O(1)` | Only a few integer variables are used. |

## Edge Cases

- num = 1 (smallest perfect square)
- num = 2 (non‑square, quickly eliminated)
- Very large num close to 2^31‑1 to test overflow handling

---

## Interview Tips

- Mention that mid*mid fits in 64‑bit Python int, but in languages like Java use long to avoid overflow.
- Explain why binary search works because the function f(x)=x^2 is strictly increasing for x>=0.
- If asked, discuss alternative methods such as Newton's method for faster convergence.

## Follow-up Questions

- Can you solve it using Newton's method?
- How would you handle the problem if the input were a 64‑bit integer?
- What if you needed to return the integer square root instead of a boolean?

## Key Takeaways

- **Binary search** can be applied to monotonic numeric functions, not just arrays.
- Always consider overflow when squaring large numbers.
- Choosing the right search bounds (1 to num) simplifies the logic.

## Related Problems

- Sqrt(x) (LeetCode 69)
- Valid Perfect Square (LeetCode 367)
- Find the Smallest Divisor Given a Threshold (LeetCode 1283)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
