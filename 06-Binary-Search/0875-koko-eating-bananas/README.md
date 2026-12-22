# 875. Koko Eating Bananas

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search on Answer |
| **LeetCode** | [Open problem](https://leetcode.com/problems/koko-eating-bananas/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Koko loves to eat bananas. There are `n` piles of bananas, the `i^th` pile has `piles[i]` bananas. The guards have gone and will come back in `h` hours.

Koko can decide her bananas-per-hour eating speed of `k`. Each hour, she chooses some pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the **minimum** integer `k` such that she can eat all the bananas **within** `h` hours.

 

**Example 1:**

**Input:** piles = [3,6,7,11], h = 8

**Output:** 4

**Explanation:**

At a speed of 4 bananas per hour, Koko takes 1, 2, 2, and 3 hours to finish the respective piles, totaling 8 hours.

**Example 2:**

**Input:** piles = [30,11,23,4,20], h = 5

**Output:** 30

**Explanation:**

Koko must finish each pile in exactly 1 hour, so her minimum eating speed must be 30 bananas per hour.

**Example 3:**

**Input:** piles = [30,11,23,4,20], h = 6

**Output:** 23

**Explanation:**

At a speed of 23 bananas per hour, Koko takes 2 hours for the first pile and 1 hour for each remaining pile, totaling 6 hours.

 

**Constraints:**

	- `1 <= piles.length <= 10^4`

	- `piles.length <= h <= 10^9`

	- `1 <= piles[i] <= 10^9`

---

## Brute Force

Try every possible speed k from 1 to max(piles) and simulate the hours, which is O(max(piles) * n) and infeasible for large values.

## Intuition

The required speed k is monotonic: if a speed works, any larger speed also works. Therefore we can **binary search** the smallest k that satisfies the hour constraint.

## Optimal Approach

Use **binary search** over the range [1, max(piles)] and a helper that computes total hours needed for a given speed using ceiling division.

## Step-by-Step Algorithm

1. Set low=1 and high=max(piles).
2. While low<high, compute mid=(low+high)//2.
3. Calculate hours needed with speed mid: sum((pile+mid-1)//mid for each pile).
4. If hours<=h, the speed is sufficient so set high=mid; else set low=mid+1.
5. When loop ends, low is the minimal feasible speed.

## Dry Run

- piles=[3,6,7,11], h=8 → low=1, high=11
- mid=6 → hours=1+1+2+2=6 ≤8 → high=6
- mid=3 → hours=1+2+3+4=10 >8 → low=4
- mid=5 → hours=1+2+2+3=8 ≤8 → high=5
- mid=4 → hours=1+2+2+3=8 ≤8 → high=4
- loop ends, answer=4

---

## Code

```python
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Helper to compute required hours for a given speed k
        def hours_needed(k: int) -> int:
            total = 0
            for p in piles:
                # ceiling division without float
                total += (p + k - 1) // k
            return total

        low, high = 1, max(piles)
        while low < high:
            mid = (low + high) // 2
            if hours_needed(mid) <= h:
                high = mid  # mid works, try smaller
            else:
                low = mid + 1  # mid too slow
        return low
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n log M)` | Each check scans all piles (O(n)) and binary search runs log M times where M is max(piles). |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- h equals number of piles (must eat each pile in one hour → answer = max(piles))
- h is very large (speed can be 1)
- All piles have the same size
- Single pile

---

## Interview Tips

- Clarify that speed k must be an integer and that eating less than k finishes the hour.
- Explain monotonicity to justify binary search.
- Mention using ceiling division to compute hours per pile efficiently.
- Discuss handling large h (possible answer 1) and large pile values (use 64‑bit ints).

## Follow-up Questions

- Can you solve it without binary search using a different technique?
- How would you adapt the solution if Koko could eat from multiple piles in the same hour?
- What if the speed could be a real number?

## Key Takeaways

- **Monotonic property** enables binary search on answer space.
- Use **ceil division** ( (a+b-1)//b ) to avoid floating point.
- When searching for a minimum feasible value, keep the invariant low<high and move high=mid on success.

## Related Problems

- Minimum Size Subarray Sum
- Capacity To Ship Packages Within D Days
- Find Minimum Speed to Arrive on Time
- Split Array Largest Sum

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
