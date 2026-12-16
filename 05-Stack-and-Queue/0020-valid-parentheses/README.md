# 20. Valid Parentheses

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Stack and Queue |
| **Pattern** | Stack for matching brackets |
| **LeetCode** | [Open problem](https://leetcode.com/problems/valid-parentheses/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

	- Open brackets must be closed by the same type of brackets.

	- Open brackets must be closed in the correct order.

	- Every close bracket has a corresponding open bracket of the same type.

 

**Example 1:**

**Input:** s = "()"

**Output:** true

**Example 2:**

**Input:** s = "()[]{}"

**Output:** true

**Example 3:**

**Input:** s = "(]"

**Output:** false

**Example 4:**

**Input:** s = "([])"

**Output:** true

**Example 5:**

**Input:** s = "([)]"

**Output:** false

 

**Constraints:**

	- `1 <= s.length <= 10^4`

	- `s` consists of parentheses only `'()[]{}'`.

---

## Brute Force

Iterate over all possible pairs and repeatedly remove matching adjacent pairs, which can be O(n^2) in the worst case because each removal may require scanning the string again.

## Intuition

The problem is naturally a **LIFO** situation: the most recent opening bracket must be closed first. By pushing opening brackets onto a **stack** and popping when a matching closing bracket appears, we can verify both type and order in a single pass.

## Optimal Approach

Use a **stack** to store opening brackets and a **hash map** to map closing brackets to their corresponding opening ones. When a closing bracket is seen, check the top of the stack.

## Step-by-Step Algorithm

1. Initialize an empty stack and a map: {')':'(','}':'{',']':'['}.
2. Iterate through each character c in the string s.
3. If c is an opening bracket, push it onto the stack.
4. If c is a closing bracket, check if the stack is non‑empty and its top equals map[c]; if so, pop the stack, otherwise return false.
5. After the loop, return true if the stack is empty, else false.

## Dry Run

- s = "([)]"
- stack = []
- c='(' → push '(' → stack=['(']
- c='[' → push '[' → stack=['(','[']
- c=')' → top='[' ≠ '(' → mismatch → return false

---

## Code

```python
class Solution:
    def isValid(self, s: str) -> bool:
        # Map each closing bracket to its corresponding opening bracket
        pair = {')': '(', '}': '{', ']': '['}
        stack = []
        for ch in s:
            if ch in pair.values():  # opening bracket
                stack.append(ch)
            else:  # closing bracket
                if not stack or stack[-1] != pair[ch]:
                    return False
                stack.pop()
        # Valid if no unmatched opening brackets remain
        return not stack
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is processed once. |
| **Space** | `O(n)` | In the worst case all characters are opening brackets stored in the stack. |

## Edge Cases

- Empty string (though constraints guarantee length≥1)
- String with only opening brackets
- String with only closing brackets
- Mismatched types like "(]"

---

## Interview Tips

- Clarify that the input contains only the six bracket characters.
- Mention early exit when a closing bracket appears with an empty stack.
- Explain why a stack naturally models the nesting order.
- State the time and space complexities clearly.

## Follow-up Questions

- Can you solve it with O(1) extra space by modifying the string?
- How would you extend the solution to support other types of delimiters?
- What if the input could contain other characters?

## Key Takeaways

- Use a **stack** for problems with nested or paired structures.
- A **hash map** for quick bracket‑type lookup simplifies code.
- Validate **order** and **type** simultaneously in one pass.

## Related Problems

- LeetCode 20. Valid Parentheses
- LeetCode 921. Minimum Add to Make Parentheses Valid
- LeetCode 1124. Longest Well‑Performing Interval
- LeetCode 394. Decode String

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
