# 150. Evaluate Reverse Polish Notation

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Stack evaluation |
| **LeetCode** | [Open problem](https://leetcode.com/problems/evaluate-reverse-polish-notation/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an array of strings `tokens` that represents an arithmetic expression in a Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the value of the expression.

**Note** that:

	- The valid operators are `'+'`, `'-'`, `'*'`, and `'/'`.

	- Each operand may be an integer or another expression.

	- The division between two integers always **truncates toward zero**.

	- There will not be any division by zero.

	- The input represents a valid arithmetic expression in a reverse polish notation.

	- The answer and all the intermediate calculations can be represented in a **32-bit** integer.

 

**Example 1:**

```
Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
```

**Example 2:**

```
Input: tokens = ["4","13","5","/","+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6
```

**Example 3:**

```
Input: tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22
Explanation: ((10 * (6 / ((9 + 3) * -11))) + 17) + 5
= ((10 * (6 / (12 * -11))) + 17) + 5
= ((10 * (6 / -132)) + 17) + 5
= ((10 * 0) + 17) + 5
= (0 + 17) + 5
= 17 + 5
= 22
```

 

**Constraints:**

	- `1 <= tokens.length <= 10^4`

	- `tokens[i]` is either an operator: `"+"`, `"-"`, `"*"`, or `"/"`, or an integer in the range `[-200, 200]`.

---

## Brute Force

Scan the tokens repeatedly, each time reducing one operator with its two operands, leading to O(n^2) time.

## Intuition

Using a **stack** lets us keep the most recent operands ready for the next operator. When we see an operator we pop the two top numbers, compute the result, and push it back, so each token is processed exactly once.

## Optimal Approach

Maintain a **stack** of integers; for each token, push numbers and apply **stack pop** for operators, handling division with truncation toward zero.

## Step-by-Step Algorithm

1. **Initialize** an empty stack.
2. Iterate over each token in the input array.
3. If the token is a number, **push** its integer value onto the stack.
4. If the token is an operator, **pop** the top two values (second operand first), compute the result, and **push** the result back.
5. After processing all tokens, the stack contains a single value – the final answer.

## Dry Run

- tokens = ["2","1","+","3","*"]
- stack=[] -> push 2 => [2]
- push 1 => [2,1]
- operator '+' => pop 1,2 => 2+1=3 => push 3 => [3]
- push 3 => [3,3]
- operator '*' => pop 3,3 => 3*3=9 => push 9 => [9]
- result = 9

---

## Code

```python
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()
                if token == '+':
                    res = a + b
                elif token == '-':
                    res = a - b
                elif token == '*':
                    res = a * b
                else:  # '/'
                    # Truncate toward zero
                    res = int(a / b)
                stack.append(res)
        return stack[0]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each token is processed once with O(1) stack operations. |
| **Space** | `O(n)` | In the worst case all numbers are pushed before any operator appears. |

## Edge Cases

- Single number token
- Negative numbers
- Division truncating toward zero

---

## Interview Tips

- Clarify that division should truncate toward zero and use int(a/b) for Python 3.
- Mention handling of negative numbers correctly.
- Explain why a stack is natural for RPN evaluation.

## Follow-up Questions

- How would you modify the solution to support additional operators like '^'?
- Can you evaluate the expression without using extra space?

## Key Takeaways

- **Stack** is ideal for evaluating postfix expressions.
- Always pop the second operand first to preserve order.
- Use int(a/b) for truncating division toward zero in Python.

## Related Problems

- Valid Parentheses
- Basic Calculator II
- Design a Stack With Increment Operation

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
