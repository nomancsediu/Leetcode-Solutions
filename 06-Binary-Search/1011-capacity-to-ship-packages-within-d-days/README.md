# 1011. Capacity To Ship Packages Within D Days

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search on Answer |
| **LeetCode** | [Open problem](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

A conveyor belt has packages that must be shipped from one port to another within `days` days.

The `i^th` package on the conveyor belt has a weight of `weights[i]`. Each day, we load the ship with packages on the conveyor belt (in the order given by `weights`). We may not load more weight than the maximum weight capacity of the ship.

Return the least weight capacity of the ship that will result in all the packages on the conveyor belt being shipped within `days` days.

 

**Example 1:**

```
Input: weights = [1,2,3,4,5,6,7,8,9,10], days = 5
Output: 15
Explanation: A ship capacity of 15 is the minimum to ship all the packages in 5 days like this:
1st day: 1, 2, 3, 4, 5
2nd day: 6, 7
3rd day: 8
4th day: 9
5th day: 10

Note that the cargo must be shipped in the order given, so using a ship of capacity 14 and splitting the packages into parts like (2, 3, 4, 5), (1, 6, 7), (8), (9), (10) is not allowed.
```

**Example 2:**

```
Input: weights = [3,2,2,4,1,4], days = 3
Output: 6
Explanation: A ship capacity of 6 is the minimum to ship all the packages in 3 days like this:
1st day: 3, 2
2nd day: 2, 4
3rd day: 1, 4
```

**Example 3:**

```
Input: weights = [1,2,3,1,1], days = 4
Output: 3
Explanation:
1st day: 1
2nd day: 2
3rd day: 3
4th day: 1, 1
```

 

**Constraints:**

	- `1 <= days <= weights.length <= 5 * 10^4`

	- `1 <= weights[i] <= 500`

---

## Brute Force

Try every possible capacity from max(weights) to sum(weights) and simulate shipping, which is O((sum‑max)*n) and too slow.

## Intuition

The required capacity is monotonic: if a capacity C works, any larger capacity also works. **Binary search** on this monotonic range lets us find the minimal feasible C efficiently.

## Optimal Approach

Use **binary search** over the search space [max(weights), sum(weights)] and a helper that checks in O(n) whether a given capacity can ship within the allowed days.

## Step-by-Step Algorithm

1. Set low = max(weights) and high = sum(weights).
2. While low < high, compute mid = (low+high)//2.
3. Run a **feasibility check**: iterate weights, accumulate daily load, start a new day when adding the next weight would exceed mid, count days used.
4. If days used ≤ given days, high = mid (mid is sufficient); else low = mid+1.
5. Return low as the minimal capacity.

## Dry Run

- weights=[1,2,3,4,5,6,7,8,9,10], days=5; low=10, high=55
- mid=32 → can ship in 2 days ≤5 → high=32
- mid=21 → ships in 3 days ≤5 → high=21
- mid=15 → ships in 5 days ≤5 → high=15
- mid=12 → ships in 6 days >5 → low=13
- mid=14 → ships in 6 days >5 → low=15
- low==high==15 → answer 15

---

## Code

```python
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        # lower bound is the heaviest single package
        low = max(weights)
        # upper bound is shipping everything in one day
        high = sum(weights)
        # binary search for minimal feasible capacity
        while low < high:
            mid = (low + high) // 2
            # check if we can ship with capacity mid
            needed = 1  # at least one day
            cur = 0
            for w in weights:
                if cur + w > mid:
                    needed += 1
                    cur = 0
                cur += w
            if needed <= days:
                high = mid
            else:
                low = mid + 1
        return low
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n log S)` | Each feasibility check scans the array (O(n)) and binary search runs log of the weight range S (=sum‑max). |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- days equals 1 (capacity must be total sum)
- days equals len(weights) (capacity is max weight)
- All weights identical
- Very large sum causing high‑low range but still log‑scale

---

## Interview Tips

- Clarify that order of packages cannot be changed.
- Explain why the feasibility function is monotonic.
- Mention using long/int to avoid overflow in other languages.
- Discuss early exit if days count exceeds limit during check.

## Follow-up Questions

- Can you solve it with O(n) time without binary search? (use prefix sums and DP)
- What if weights can be negative?
- How would you modify if you could split a package across days?

## Key Takeaways

- **Monotonic predicate** enables binary search on answer space.
- **Feasibility check** is often a linear scan that counts resources (days, workers, etc.).
- Choosing **low = max(weights)** and **high = sum(weights)** gives tight bounds.

## Related Problems

- 410. Split Array Largest Sum
- 1011. Capacity To Ship Packages Within D Days (same problem)
- 1231. Divide Chocolate
- 1642. Furthest Building You Can Reach

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
