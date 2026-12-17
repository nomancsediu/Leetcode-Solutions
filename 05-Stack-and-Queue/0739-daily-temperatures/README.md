# 739. Daily Temperatures

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Monotonic Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/daily-temperatures/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array of integers `temperatures` represents the daily temperatures, return an array `answer` such that `answer[i]` is the number of days you have to wait after the `i^th` day to get a warmer temperature. If there is no future day for which this is possible, keep `answer[i] == 0` instead.

 

**Example 1:**

```
Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
```
**Example 2:**

```
Input: temperatures = [30,40,50,60]
Output: [1,1,1,0]
```
**Example 3:**

```
Input: temperatures = [30,60,90]
Output: [1,1,0]
```

 

**Constraints:**

	- `1 <= temperatures.length <= 10^5`

	- `30 <= temperatures[i] <= 100`

---

## Brute Force

For each day scan forward until a warmer temperature is found, giving O(n^2) time.

## Intuition

By keeping a **stack of indices** with decreasing temperatures, we can instantly find the next warmer day for each element when a higher temperature appears, because the stack guarantees that any index below a higher temperature has not yet found a warmer day.

## Optimal Approach

Use a **monotonic decreasing stack** to store indices of days whose next warmer temperature hasn't been discovered yet.

## Step-by-Step Algorithm

1. Initialize an answer array filled with 0s and an empty stack.
2. Iterate over temperatures with index i.
3. While the stack is not empty and temperatures[i] > temperatures[stack.top], pop the top index j and set answer[j] = i - j.
4. Push the current index i onto the stack.
5. After the loop, remaining indices in the stack already have answer 0.

## Dry Run

- temps=[73,74,75,71,69,72,76,73], ans=[0]*8, stack=[]
- i=0,73: stack empty → push 0 → stack=[0]
- i=1,74: 74>73, pop 0, ans[0]=1-0=1; push 1 → stack=[1]
- i=2,75: 75>74, pop 1, ans[1]=1; push 2 → stack=[2]
- i=3,71: 71<75 → push 3 → stack=[2,3]
- i=4,69: 69<71 → push 4 → stack=[2,3,4]
- i=5,72: 72>69 pop4 ans[4]=1; 72>71 pop3 ans[3]=2; push5 → stack=[2,5]
- i=6,76: 76>72 pop5 ans[5]=1; 76>75 pop2 ans[2]=4; push6 → stack=[6]
- i=7,73: 73<76 → push7 → stack=[6,7]; end loop, ans[6]=ans[7]=0.

---

## Code

```python
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []  # stores indices with decreasing temps
        for i, temp in enumerate(temperatures):
            # Resolve previous colder days
            while stack and temp > temperatures[stack[-1]]:
                j = stack.pop()
                answer[j] = i - j
            stack.append(i)
        return answer
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each index is pushed and popped at most once. |
| **Space** | `O(n)` | The stack may hold up to n indices in the worst case. |

## Edge Cases

- Single element array → answer is [0].
- All temperatures decreasing → all answers remain 0.
- All temperatures equal → all answers remain 0.

---

## Interview Tips

- Explain why a monotonic stack works before coding.
- Mention that the stack stores indices, not values, to compute distances.
- Clarify handling of the final stack (answers stay 0).
- Discuss time and space complexity clearly.

## Follow-up Questions

- Can you solve it using only O(1) extra space?
- How would you modify the solution for circular temperature arrays?

## Key Takeaways

- **Monotonic stack** is ideal for next greater element problems.
- Push indices to compute distances later.
- Each element is processed a constant number of times.

## Related Problems

- Next Greater Element I
- Next Greater Element II
- Find the Largest Rectangle in Histogram
- Sliding Window Maximum

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
