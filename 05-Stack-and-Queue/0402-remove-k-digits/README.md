# 402. Remove K Digits

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Monotonic Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/remove-k-digits/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given string num representing a non-negative integer `num`, and an integer `k`, return the smallest possible integer after removing `k` digits from `num`.

 

**Example 1:**

```
Input: num = "1432219", k = 3
Output: "1219"
Explanation: Remove the three digits 4, 3, and 2 to form the new number 1219 which is the smallest.
```

**Example 2:**

```
Input: num = "10200", k = 1
Output: "200"
Explanation: Remove the leading 1 and the number is 200. Note that the output must not contain leading zeroes.
```

**Example 3:**

```
Input: num = "10", k = 2
Output: "0"
Explanation: Remove all the digits from the number and it is left with nothing which is 0.
```

 

**Constraints:**

	- `1 <= k <= num.length <= 10^5`

	- `num` consists of only digits.

	- `num` does not have any leading zeros except for the zero itself.

---

## Brute Force

Try all combinations of removing k digits which is O(n choose k) and infeasible for n up to 10^5.

## Intuition

We want the smallest possible number, so whenever a digit is larger than the next one we should delete it because a smaller digit later will shift left and reduce the value. By repeatedly removing such “peak” digits we end up with a monotonic increasing sequence that yields the minimal result.

## Optimal Approach

Use a **monotonic increasing stack** to greedily discard digits that break the increasing order while we still have deletions left.

## Step-by-Step Algorithm

1. Iterate over each character c in the string num.
2. While k>0, the stack is not empty, and the top of the stack > c, pop the stack and decrement k (remove a larger preceding digit).
3. Push c onto the stack.
4. After the loop, if k>0 remove the last k digits from the stack (they are the largest remaining).
5. Convert the stack to a string, strip leading zeros, and return "0" if the result is empty.

## Dry Run

- num="1432219", k=3
- stack=[], k=3
- c='1' -> push -> [1]
- c='4' -> top 1<4, push -> [1,4]
- c='3' -> top 4>3 and k>0 -> pop 4, k=2; now top 1<3, push 3 -> [1,3]
- c='2' -> top 3>2 and k>0 -> pop 3, k=1; top 1<2, push 2 -> [1,2]
- c='2' -> top 2<=2, push -> [1,2,2]
- c='1' -> top 2>1 and k>0 -> pop 2, k=0; push 1 -> [1,2,1]
- c='9' -> k=0, push -> [1,2,1,9]
- k=0, result "1219".

---

## Code

```python
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for c in num:
            # Remove larger previous digits while we still can delete
            while k and stack and stack[-1] > c:
                stack.pop()
                k -= 1
            stack.append(c)
        # If deletions remain, remove from the end (largest digits)
        if k:
            stack = stack[:-k]
        # Build result and strip leading zeros
        result = ''.join(stack).lstrip('0')
        return result if result else '0'
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each digit is pushed and popped at most once. |
| **Space** | `O(n)` | The stack may hold all digits in the worst case. |

## Edge Cases

- k equals length of num → return "0"
- Result has leading zeros after deletions → strip them
- All digits are non‑decreasing → need to delete from the end

---

## Interview Tips

- Explain why a greedy stack works and why we never need to look back after a pop.
- Mention handling of leading zeros and the final k>0 case.
- State the time/space complexity clearly and why it meets constraints.

## Follow-up Questions

- How would you modify the algorithm to return the largest possible number after removing k digits?
- Can you solve the problem in O(1) extra space by modifying the input string in place?

## Key Takeaways

- **Monotonic stack** is ideal for problems that need to maintain an increasing/decreasing order while processing a sequence.
- Greedy removal of a larger preceding element yields the optimal minimal result.
- Always handle leftover deletions and leading zeros after the main loop.

## Related Problems

- 402. Remove K Digits
- 84. Largest Rectangle in Histogram
- 225. Implement Stack using Queues

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
