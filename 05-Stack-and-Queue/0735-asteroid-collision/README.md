# 735. Asteroid Collision

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/asteroid-collision/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

We are given an array `asteroids` of integers representing asteroids in a row. The indices of the asteroid in the array represent their relative position in space.

For each asteroid, the absolute value represents its size, and the sign represents its direction (positive meaning right, negative meaning left). Each asteroid moves at the same speed.

Find out the state of the asteroids after all collisions. If two asteroids meet, the smaller one will explode. If both are the same size, both will explode. Two asteroids moving in the same direction will never meet.

 

**Example 1:**

```
Input: asteroids = [5,10,-5]
Output: [5,10]
Explanation: The 10 and -5 collide resulting in 10. The 5 and 10 never collide.
```

**Example 2:**

```
Input: asteroids = [8,-8]
Output: []
Explanation: The 8 and -8 collide exploding each other.
```

**Example 3:**

```
Input: asteroids = [10,2,-5]
Output: [10]
Explanation: The 2 and -5 collide resulting in -5. The 10 and -5 collide resulting in 10.
```

**Example 4:**

```
Input: asteroids = [3,5,-6,2,-1,4]​​​​​​​
Output: [-6,2,4]
Explanation: The asteroid -6 makes the asteroid 3 and 5 explode, and then continues going left. On the other side, the asteroid 2 destroys -1. Since 2 and 4 are both moving right, they never collide.
```

 

**Constraints:**

	- `2 <= asteroids.length <= 10^4`

	- `-1000 <= asteroids[i] <= 1000`

	- `asteroids[i] != 0`

---

## Brute Force

Simulate every pairwise collision by checking all possible meeting points, leading to O(n^2) time as each asteroid could be compared with many others.

## Intuition

When a right‑moving asteroid meets a left‑moving one, only the most recent right‑moving asteroid can affect the outcome. By keeping a **stack** of surviving right‑moving asteroids we can resolve collisions in one pass.

## Optimal Approach

Use a **stack** to store asteroids that are moving right (positive). When a left‑moving asteroid (negative) appears, compare it with the top of the stack and resolve collisions until it either explodes or survives.

## Step-by-Step Algorithm

1. Initialize an empty stack.
2. Iterate through each asteroid in the input array.
3. If the current asteroid is moving right (positive) or the stack is empty or the top of the stack is also moving left, push it onto the stack.
4. If the current asteroid is moving left (negative), repeatedly compare its absolute size with the top of the stack (which must be positive):   • If the top is smaller, pop the stack and continue the comparison.   • If the top is equal, pop the stack and discard the current asteroid (both explode).   • If the top is larger, discard the current asteroid (it explodes).
5. After processing all asteroids, the stack contains the final state in order.

## Dry Run

- Input [5,10,-5]: stack=[] → push 5 → [5]; push 10 → [5,10]; encounter -5, compare with 10 (10>5) so -5 explodes; final stack [5,10]

---

## Code

```python
class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            # Process left‑moving asteroid against stack of right‑moving ones
            while stack and a < 0 < stack[-1]:
                if stack[-1] < -a:  # stack top smaller, it explodes
                    stack.pop()
                    continue
                elif stack[-1] == -a:  # equal size, both explode
                    stack.pop()
                # In both equal or larger case, current asteroid is destroyed
                break
            else:
                # No collision or current asteroid survived
                stack.append(a)
        return stack
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each asteroid is pushed and popped at most once. |
| **Space** | `O(n)` | In the worst case all asteroids move right and are stored in the stack. |

## Edge Cases

- All asteroids moving in the same direction
- All collisions result in mutual destruction
- Large positive asteroid followed by many smaller negatives
- Alternating signs with equal sizes

---

## Interview Tips

- Clarify that collisions only happen when a positive asteroid meets a negative one to its right.
- Explain why a stack works: it naturally keeps the last unresolved right‑moving asteroid.
- Mention handling of equal sizes where both explode.
- State the time and space complexities explicitly.

## Follow-up Questions

- Can you solve it using only O(1) extra space?
- How would you modify the solution if asteroids had different speeds?
- What if you needed to return the indices of the surviving asteroids instead of their values?

## Key Takeaways

- **Stack** is ideal for problems where the latest element influences future decisions.
- **Greedy** removal: resolve collisions immediately as they occur.
- Maintain **monotonic** behavior – only right‑moving asteroids are kept pending.

## Related Problems

- 735. Asteroid Collision
- 901. Online Stock Span
- 225. Implement Stack using Queues
- 239. Sliding Window Maximum

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
