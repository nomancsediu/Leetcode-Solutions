# 853. Car Fleet

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Sorting + Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/car-fleet/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

There are `n` cars at given miles away from the starting mile 0, traveling to reach the mile `target`.

You are given two integer arrays `position` and `speed`, both of length `n`, where `position[i]` is the starting mile of the `i^th` car and `speed[i]` is the speed of the `i^th` car in miles per hour.

A car cannot pass another car, but it can catch up and then travel next to it at the speed of the slower car.

A **car fleet** is a single car or a group of cars driving next to each other. The speed of the car fleet is the **minimum** speed of any car in the fleet.

If a car catches up to a car fleet at the mile `target`, it will still be considered as part of the car fleet.

Return the number of car fleets that will arrive at the destination.

 

**Example 1:**

**Input:** target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]

**Output:** 3

**Explanation:**

	- The cars starting at 10 (speed 2) and 8 (speed 4) become a fleet, meeting each other at 12. The fleet forms at `target`.

	- The car starting at 0 (speed 1) does not catch up to any other car, so it is a fleet by itself.

	- The cars starting at 5 (speed 1) and 3 (speed 3) become a fleet, meeting each other at 6. The fleet moves at speed 1 until it reaches `target`.

**Example 2:**

**Input:** target = 10, position = [3], speed = [3]

**Output:** 1

**Explanation:**

There is only one car, hence there is only one fleet.

**Example 3:**

**Input:** target = 100, position = [0,2,4], speed = [4,2,1]

**Output:** 1

**Explanation:**

	- The cars starting at 0 (speed 4) and 2 (speed 2) become a fleet, meeting each other at 4. The car starting at 4 (speed 1) travels to 5.

	- Then, the fleet at 4 (speed 2) and the car at position 5 (speed 1) become one fleet, meeting each other at 6. The fleet moves at speed 1 until it reaches `target`.

 

**Constraints:**

	- `n == position.length == speed.length`

	- `1 <= n <= 10^5`

	- `0 < target <= 10^6`

	- `0 <= position[i] < target`

	- All the values of `position` are **unique**.

	- `0 < speed[i] <= 10^6`

---

## Brute Force

Simulate each car moving step by step and check collisions, which is O(n*simulation_time) and infeasible for large inputs

## Intuition

If we process cars from the farthest to the nearest, we can compute each car's arrival time at the target. **A car can only join a fleet ahead of it if its arrival time is less than or equal to the fleet's arrival time**; otherwise it starts a new fleet. This works because cars cannot pass each other.

## Optimal Approach

Use **sorting** by position descending and a **stack** (or simple variable) to keep the longest arrival time seen so far, which represents the lead fleet's arrival time.

## Step-by-Step Algorithm

1. Pair each car's position with its speed and sort the pairs by position in descending order.
2. For each car in that order compute its time to reach the target: (target‑position)/speed.
3. If the computed time is greater than the current maximum time on the stack, it cannot catch up and forms a new fleet; push this time onto the stack (or update the max).
4. Otherwise the car joins the fleet represented by the top of the stack, so do nothing.
5. After processing all cars, the number of elements in the stack equals the number of fleets.

## Dry Run

- target=12, positions/speeds sorted descending: [(10,2),(8,4),(5,1),(3,3),(0,1)]
- Compute times: 10→1.0, 8→1.0, 5→7.0, 3→3.0, 0→12.0
- Stack start empty. 1.0 > -inf → push 1.0 (fleet#1).
- Next 1.0 ≤ top 1.0 → joins fleet#1, no push.
- 7.0 > top 1.0 → push 7.0 (fleet#2).
- 3.0 ≤ top 7.0 → joins fleet#2.
- 12.0 > top 7.0 → push 12.0 (fleet#3).
- Stack size=3 → answer 3.

---

## Code

```python
class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # Pair positions with speeds and sort by position descending (farther cars first)
        cars = sorted(zip(position, speed), key=lambda x: -x[0])
        stack = []  # will store arrival times of leading fleets
        for pos, spd in cars:
            time = (target - pos) / spd  # time to reach target
            # If this car cannot catch up to the fleet ahead, it starts a new fleet
            if not stack or time > stack[-1]:
                stack.append(time)
        return len(stack)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n log n)` | Sorting dominates the runtime, the scan is linear. |
| **Space** | `O(n)` | We store the sorted list of pairs; the stack holds at most n times. |

## Edge Cases

- All cars have the same position (not allowed by constraints, but handle gracefully)
- Only one car
- Cars already sorted in increasing position
- Very large n up to 1e5
- Cars with extremely high speeds leading to tiny times

---

## Interview Tips

- Clarify that cars cannot overtake, so ordering by position is safe.
- Explain why processing from the farthest car simplifies the problem.
- Mention that floating‑point division is fine because we only compare relative times, not exact values.
- If asked, discuss handling precision by using fractions or comparing cross‑multiplied values.

## Follow-up Questions

- Can we solve it without floating point arithmetic?
- How would the solution change if cars could overtake?
- What if we needed to return the composition of each fleet, not just the count?

## Key Takeaways

- **Sort by position** to impose a natural order when overtaking is prohibited
- **Monotonic stack / running maximum** to count groups based on a monotone property
- **Arrival time comparison** replaces explicit simulation

## Related Problems

- Car Fleet II
- Maximum Number of Drones That Can Reach the Destination
- Frog Jump
- Number of Visible People in a Queue

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
