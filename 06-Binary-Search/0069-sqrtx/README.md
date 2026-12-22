# 69. Sqrt(x)

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Binary Search |
| **Pattern** | Binary Search |
| **LeetCode** | [Open problem](https://leetcode.com/problems/sqrtx/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a non-negative integer `x`, return the square root of `x` rounded down to the nearest integer. The returned integer should be **non-negative** as well.

You **must not use** any built-in exponent function or operator.

	- For example, do not use `pow(x, 0.5)` in c++ or `x ** 0.5` in python.

 

**Example 1:**

```
Input: x = 4
Output: 2
Explanation: The square root of 4 is 2, so we return 2.
```

**Example 2:**

```
Input: x = 8
Output: 2
Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.
```

 

**Constraints:**

	- `0 <= x <= 2^31 - 1`

---

## Brute Force

Check each integer i from 0 up to x and return the largest i where i*i <= x; this runs in O(x) time.

## Intuition

The square root is the boundary where i*i transitions from <= x to > x. **Binary search** efficiently narrows this monotonic condition, giving logarithmic time.

## Optimal Approach

Use **binary search** on the range [0, x] (or [0, x//2+1]) to find the greatest mid whose square does not exceed x.

## Step-by-Step Algorithm

1. Initialize low=0 and high=x (or x//2+1) and answer=0.
2. While low <= high, compute mid = (low+high)//2.
3. If mid*mid <= x, set answer=mid and move low = mid+1 to search larger values.
4. Else, move high = mid-1 to search smaller values.

## Dry Run

- x=8: low=0,high=8,mid=4,4*4>8 → high=3
- low=0,high=3,mid=1,1*1<=8 → ans=1, low=2
- low=2,high=3,mid=2,2*2<=8 → ans=2, low=3
- low=3,high=3,mid=3,3*3>8 → high=2 → loop ends, return ans=2

---

## Code

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        # Edge cases
        if x < 2:
            return x
        low, high = 1, x // 2
        ans = 0
        while low <= high:
            mid = (low + high) // 2
            # Use division to avoid overflow: mid*mid <= x  <=>  mid <= x//mid
            if mid <= x // mid:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log x)` | Each iteration halves the search interval. |
| **Space** | `O(1)` | Only a few integer variables are used. |

## Edge Cases

- x=0 should return 0
- x=1 should return 1
- Maximum int 2^31-1 still fits in 64‑bit multiplication
- Avoid overflow by using mid > x//mid instead of mid*mid

---

## Interview Tips

- Clarify that the answer must be the floor of the real sqrt.
- Mention handling of overflow and why using division is safer.
- Explain why binary search works on a monotonic predicate (mid*mid <= x).
- State the time and space complexities explicitly.

## Follow-up Questions

- Can you implement it without multiplication to avoid overflow?
- How would you adapt the solution for floating‑point sqrt with a given precision?
- What if the input range were up to 10^18?

## Key Takeaways

- **Binary search** is ideal for finding boundaries in monotonic functions.
- When dealing with multiplication overflow, compare using division (mid > x//mid).
- Always consider edge cases like 0 and 1.

## Related Problems

- Sqrt(x) (LeetCode 69)
- Implement sqrt(x) using Newton's method
- Search Insert Position
- Find the Smallest Divisor Given a Threshold

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
