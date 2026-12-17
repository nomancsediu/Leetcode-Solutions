# 232. Implement Queue using Stacks

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Stack and Queue |
| **Pattern** | Two-Stack Queue |
| **LeetCode** | [Open problem](https://leetcode.com/problems/implement-queue-using-stacks/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Implement a first in first out (FIFO) queue using only two stacks. The implemented queue should support all the functions of a normal queue (`push`, `peek`, `pop`, and `empty`).

Implement the `MyQueue` class:

	- `void push(int x)` Pushes element x to the back of the queue.

	- `int pop()` Removes the element from the front of the queue and returns it.

	- `int peek()` Returns the element at the front of the queue.

	- `boolean empty()` Returns `true` if the queue is empty, `false` otherwise.

**Notes:**

	- You must use **only** standard operations of a stack, which means only `push to top`, `peek/pop from top`, `size`, and `is empty` operations are valid.

	- Depending on your language, the stack may not be supported natively. You may simulate a stack using a list or deque (double-ended queue) as long as you use only a stack's standard operations.

 

**Example 1:**

```
Input
["MyQueue", "push", "push", "peek", "pop", "empty"]
[[], [1], [2], [], [], []]
Output
[null, null, null, 1, 1, false]

Explanation
MyQueue myQueue = new MyQueue();
myQueue.push(1); // queue is: [1]
myQueue.push(2); // queue is: [1, 2] (leftmost is front of the queue)
myQueue.peek(); // return 1
myQueue.pop(); // return 1, queue is [2]
myQueue.empty(); // return false
```

 

**Constraints:**

	- `1 <= x <= 9`

	- At most `100` calls will be made to `push`, `pop`, `peek`, and `empty`.

	- All the calls to `pop` and `peek` are valid.

 

**Follow-up:** Can you implement the queue such that each operation is **amortized** `O(1)` time complexity? In other words, performing `n` operations will take overall `O(n)` time even if one of those operations may take longer.

---

## Brute Force

Use a single list and shift elements on every pop/peek, giving O(n) per operation.

## Intuition

By keeping one stack for incoming elements and another for outgoing elements, we can **reverse** the order only when needed. The front of the queue is always on top of the second stack, so most operations are O(1) amortized.

## Optimal Approach

Use **two stacks**: an input stack for push operations and an output stack for pop/peek. Transfer elements from input to output only when output is empty.

## Step-by-Step Algorithm

1. **Push**: push the element onto the input stack.
2. **Transfer**: if the output stack is empty before a pop or peek, move all elements from input to output, popping each from input and pushing onto output.
3. **Peek**: after ensuring output is non‑empty, return the top of the output stack.
4. **Pop**: ensure output is non‑empty (transfer if needed) then pop and return the top of the output stack.
5. **Empty**: the queue is empty only when both stacks are empty.

## Dry Run

- Initialize: in=[], out=[]
- push(1): in=[1], out=[]
- push(2): in=[1,2], out=[]
- peek(): out empty → transfer 2 then 1 → out=[2,1]; return out.top=1
- pop(): out not empty → pop 1 → out=[2]
- empty(): in empty? no (in=[] after transfer), out not empty → false

---

## Code

```python
class MyQueue:
    def __init__(self):
        self.in_stack = []  # stack for incoming elements
        self.out_stack = []  # stack for outgoing elements
    def push(self, x: int) -> None:
        self.in_stack.append(x)
    def _transfer(self) -> None:
        # move elements only when out_stack is empty
        while self.in_stack:
            self.out_stack.append(self.in_stack.pop())
    def pop(self) -> int:
        if not self.out_stack:
            self._transfer()
        return self.out_stack.pop()
    def peek(self) -> int:
        if not self.out_stack:
            self._transfer()
        return self.out_stack[-1]
    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(1) amortized` | Each element moves at most once from input to output, so total work over n operations is O(n). |
| **Space** | `O(n)` | We store all elements in the two stacks combined. |

## Edge Cases

- Calling pop or peek on an empty queue (not allowed by constraints).
- Multiple consecutive pushes before any pop/peek.
- Repeated pops until both stacks become empty.

---

## Interview Tips

- Explain why each element is moved at most once, giving amortized O(1).
- Clarify that only standard stack operations are used.
- Mention that the two‑stack method is a classic way to simulate a queue.

## Follow-up Questions

- Can you implement a queue with only one stack?
- How would you modify the design for a deque?
- What if the stack only supports push and pop (no size or empty check)?

## Key Takeaways

- **Two‑stack reversal** to achieve FIFO behavior.
- Amortized analysis: occasional O(n) transfer spreads over many O(1) ops.
- Use **lazy transfer** only when needed.

## Related Problems

- 232. Implement Queue using Stacks
- 225. Implement Stack using Queues
- 622. Design Circular Queue
- 641. Design Circular Deque

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
