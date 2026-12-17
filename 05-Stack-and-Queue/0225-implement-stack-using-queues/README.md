# 225. Implement Stack using Queues

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Stack and Queue |
| **Pattern** | Two Queues to Simulate Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/implement-stack-using-queues/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Implement a last-in-first-out (LIFO) stack using only two queues. The implemented stack should support all the functions of a normal stack (`push`, `top`, `pop`, and `empty`).

Implement the `MyStack` class:

	- `void push(int x)` Pushes element x to the top of the stack.

	- `int pop()` Removes the element on the top of the stack and returns it.

	- `int top()` Returns the element on the top of the stack.

	- `boolean empty()` Returns `true` if the stack is empty, `false` otherwise.

**Notes:**

	- You must use **only** standard operations of a queue, which means that only `push to back`, `peek/pop from front`, `size` and `is empty` operations are valid.

	- Depending on your language, the queue may not be supported natively. You may simulate a queue using a list or deque (double-ended queue) as long as you use only a queue's standard operations.

 

**Example 1:**

```
Input
["MyStack", "push", "push", "top", "pop", "empty"]
[[], [1], [2], [], [], []]
Output
[null, null, null, 2, 2, false]

Explanation
MyStack myStack = new MyStack();
myStack.push(1);
myStack.push(2);
myStack.top(); // return 2
myStack.pop(); // return 2
myStack.empty(); // return False
```

 

**Constraints:**

	- `1 <= x <= 9`

	- At most `100` calls will be made to `push`, `pop`, `top`, and `empty`.

	- All the calls to `pop` and `top` are valid.

 

**Follow-up:** Can you implement the stack using only one queue?

---

## Brute Force

Use a list as a stack directly, achieving O(1) push/pop but violates the queue‑only constraint; time is O(1) per op but not allowed by the problem constraints.

## Intuition

By always keeping the newest element at the front of one queue we can emulate LIFO order. **After each push we rotate** all previously stored elements from the primary queue to the secondary queue, then swap their roles, so the newest element becomes the front and can be popped or peeked in O(1).

## Optimal Approach

Use **two queues** (implemented with collections.deque) where one queue holds the current stack order and the other is a temporary buffer during push operations.

## Step-by-Step Algorithm

1. **Initialize** two empty queues q1 and q2.
2. **push(x)**: enqueue x into q2, then dequeue all elements from q1 and enqueue them into q2; finally swap q1 and q2 so q1 always holds the stack order.
3. **pop()**: dequeue from q1 and return the value (front of q1 is the top of the stack).
4. **top()**: peek the front element of q1 without removing it.
5. **empty()**: check if q1 is empty.

## Dry Run

- Start: q1=[], q2=[]
- push(1): q2=[1]; q1 empty → swap → q1=[1], q2=[]
- push(2): q2=[2]; move all from q1 to q2 → q2=[2,1]; swap → q1=[2,1]
- top(): front of q1 is 2 → returns 2
- pop(): dequeue front of q1 → removes 2, q1=[1]
- empty(): q1 not empty → returns false

---

## Code

```python
class MyStack:
    def __init__(self):
        from collections import deque
        self.q1 = deque()  # primary queue holding stack order
        self.q2 = deque()  # temporary buffer for push

    def push(self, x: int) -> None:
        # enqueue new element into q2
        self.q2.append(x)
        # move all existing elements from q1 to q2
        while self.q1:
            self.q2.append(self.q1.popleft())
        # swap q1 and q2 so q1 always has the current stack
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        # front of q1 is the top of the stack
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return not self.q1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each push may move all existing elements, leading to linear time in the current size; pop, top, empty are O(1). |
| **Space** | `O(n)` | We store all elements in the queues, requiring linear extra space. |

## Edge Cases

- Popping or topping when the stack has a single element
- Multiple consecutive pushes before any pop
- Calling empty on a newly created stack

---

## Interview Tips

- Explain why we need to rotate elements on push to keep the newest at the front
- Mention that pop/top become O(1) after the costly push, which is acceptable for the constraints
- Clarify that swapping queue references avoids copying data

## Follow-up Questions

- Can you implement the stack using only **one** queue?
- How would you modify the design to support a queue with only O(1) amortized push?
- What if the queue operations were limited to only enqueue and dequeue without size()?

## Key Takeaways

- **Queue rotation** can turn FIFO into LIFO when needed
- Swapping container references is cheaper than moving elements
- Understanding trade‑offs between push‑heavy vs pop‑heavy designs

## Related Problems

- Implement Queue using Stacks
- Design Circular Deque
- Maximum Width of Binary Tree
- Valid Parentheses

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
