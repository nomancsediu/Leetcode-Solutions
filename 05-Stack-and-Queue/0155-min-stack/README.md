# 155. Min Stack

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Auxiliary Stack for tracking minima |
| **LeetCode** | [Open problem](https://leetcode.com/problems/min-stack/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the `MinStack` class:

	- `MinStack()` initializes the stack object.

	- `void push(int value)` pushes the element `value` onto the stack.

	- `void pop()` removes the element on the top of the stack.

	- `int top()` gets the top element of the stack.

	- `int getMin()` retrieves the minimum element in the stack.

You must implement a solution with `O(1)` time complexity for each function.

 

**Example 1:**

```
Input
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

Output
[null,null,null,null,-3,null,0,-2]

Explanation
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin(); // return -3
minStack.pop();
minStack.top();    // return 0
minStack.getMin(); // return -2
```

 

**Constraints:**

	- `-2^31 <= val <= 2^31 - 1`

	- Methods `pop`, `top` and `getMin` operations will always be called on **non-empty** stacks.

	- At most `3 * 10^4` calls will be made to `push`, `pop`, `top`, and `getMin`.

---

## Brute Force

Store all elements in a list and scan it to find the minimum each time; O(n) per getMin call

## Intuition

By keeping a **parallel stack** that records the current minimum at each depth, we can retrieve the minimum in **O(1)** because the top of this auxiliary stack always holds the smallest value seen so far.

## Optimal Approach

Use **two stacks**: one for the actual values and another for the running minimums. When pushing, also push the new minimum onto the min‑stack; when popping, pop from both.

## Step-by-Step Algorithm

1. Initialize two empty lists: **stack** for values and **min_stack** for current minima.
2. **push(val)**: append val to **stack**; compute new_min = val if **min_stack** is empty else min(val, min_stack[-1]) and append new_min to **min_stack**.
3. **pop()**: pop from both **stack** and **min_stack**.
4. **top()**: return the last element of **stack**.
5. **getMin()**: return the last element of **min_stack**.

## Dry Run

- Start: stack=[], min_stack=[]
- push(-2): stack=[-2], min_stack=[-2]
- push(0): stack=[-2,0], min_stack=[-2,-2]
- push(-3): stack=[-2,0,-3], min_stack=[-2,-2,-3]
- getMin(): returns -3 (min_stack[-1])
- pop(): removes -3 -> stack=[-2,0], min_stack=[-2,-2]
- top(): returns 0 (stack[-1])
- getMin(): returns -2 (min_stack[-1])

---

## Code

```python
class MinStack:
    def __init__(self):
        # main stack for values
        self.stack = []
        # auxiliary stack to keep current minimum at each depth
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        # if min_stack empty, current min is val; otherwise compare with previous min
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self) -> None:
        # guaranteed non‑empty by problem statement
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(1)` | All operations involve only constant‑time list accesses/pops/pushes |
| **Space** | `O(n)` | We store an extra value for each element in the auxiliary min stack |

## Edge Cases

- Popping the last element
- All elements equal
- Strictly decreasing sequence
- Large negative numbers

---

## Interview Tips

- Explain why a single stack cannot give O(1) getMin without extra information
- Mention that the auxiliary stack mirrors the main stack size
- Clarify that getMin, top, pop are always called on non‑empty stacks per constraints
- Discuss trade‑off of O(n) extra space vs O(1) time

## Follow-up Questions

- Can you reduce the extra space to O(1) using a different encoding?
- How would you modify the design to support getMax as well?
- What if you need to support a getMinRange(l,r) query?

## Key Takeaways

- Maintain **parallel auxiliary data structures** to cache aggregate information
- When a query must be O(1), pre‑compute and store the needed value at each step
- Use **stack** properties to synchronize auxiliary information with primary operations

## Related Problems

- 155 Min Stack
- 225 Implement Stack using Queues
- 232 Implement Queue using Stacks
- 703 Kth Largest Element in a Stream

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
