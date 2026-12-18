# 394. Decode String

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Stack for nested decoding |
| **LeetCode** | [Open problem](https://leetcode.com/problems/decode-string/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an encoded string, return its decoded string.

The encoding rule is: `k[encoded_string]`, where the `encoded_string` inside the square brackets is being repeated exactly `k` times. Note that `k` is guaranteed to be a positive integer.

You may assume that the input string is always valid; there are no extra white spaces, square brackets are well-formed, etc. Furthermore, you may assume that the original data does not contain any digits and that digits are only for those repeat numbers, `k`. For example, there will not be input like `3a` or `2[4]`.

The test cases are generated so that the length of the output will never exceed `10^5`.

 

**Example 1:**

```
Input: s = "3[a]2[bc]"
Output: "aaabcbc"
```

**Example 2:**

```
Input: s = "3[a2[c]]"
Output: "accaccacc"
```

**Example 3:**

```
Input: s = "2[abc]3[cd]ef"
Output: "abcabccdcdcdef"
```

 

**Constraints:**

	- `1 <= s.length <= 30`

	- `s` consists of lowercase English letters, digits, and square brackets `'[]'`.

	- `s` is guaranteed to be **a valid** input.

	- All the integers in `s` are in the range `[1, 300]`.

---

## Brute Force

Recursively parse the string by expanding each k[...]; each expansion may copy substrings many times leading to O(n^2) time in worst case.

## Intuition

Use a **stack** to keep track of previously built strings and repeat counts when encountering a '['; when a ']' appears we can **pop** the last count and previous string, repeat the current segment and append it, guaranteeing linear work.

## Optimal Approach

Iterate once, pushing numbers and partial results onto a **stack**; on ']' pop and build the repeated segment, then continue building the outer string.

## Step-by-Step Algorithm

1. Initialize an empty stack, a current number = 0, and a current string builder.
2. When a digit is read, update current number = current number * 10 + digit.
3. When '[' is encountered, push (current string, current number) onto the stack and reset both.
4. When a letter is read, append it to the current string builder.
5. When ']' is encountered, pop (prev_string, repeat) from the stack, set current string = prev_string + current_string * repeat.
6. After the loop, the current string holds the decoded result.

## Dry Run

- s = "3[a2[c]]"
- i=0: digit 3 → num=3
- i=1: '[' → push ("",3), reset num=0, cur=""
- i=2: 'a' → cur='a'
- i=3: digit 2 → num=2
- i=4: '[' → push ("a",2), reset, cur=""
- i=5: 'c' → cur='c'
- i=6: ']' → pop ("a",2) → cur='a' + 'c'*2 = 'acc'
- i=7: ']' → pop ("",3) → cur='' + 'acc'*3 = 'accaccacc'
- Result = 'accaccacc'

---

## Code

```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []  # each element is (prev_string, repeat_count)
        cur_num = 0
        cur_str = []
        for ch in s:
            if ch.isdigit():
                cur_num = cur_num * 10 + int(ch)  # handle multi‑digit numbers
            elif ch == '[':
                # push current context and reset for inner substring
                stack.append((''.join(cur_str), cur_num))
                cur_str = []
                cur_num = 0
            elif ch == ']':
                prev_str, repeat = stack.pop()
                cur_str = [prev_str + ''.join(cur_str) * repeat]
            else:  # letter
                cur_str.append(ch)
        return ''.join(cur_str)
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is processed a constant number of times. |
| **Space** | `O(n)` | The stack may hold at most the depth of nested brackets, bounded by n. |

## Edge Cases

- Single character without brackets, e.g., "a"
- Multiple top‑level groups, e.g., "2[ab]3[c]"
- Nested brackets with multi‑digit numbers, e.g., "12[ab]"

---

## Interview Tips

- Clarify that the input is always valid and digits only appear as repeat counts.
- Mention handling multi‑digit numbers while scanning.
- Explain why a stack naturally matches the LIFO nature of nested brackets.

## Follow-up Questions

- How would you modify the solution to work with streaming input?
- Can you solve it without extra space using recursion?

## Key Takeaways

- **Stack** is ideal for matching nested structures like parentheses or brackets.
- Maintain **state** (current string and repeat count) separately and push/pop as you enter/exit a level.
- Processing the string in one pass yields linear time.

## Related Problems

- 394. Decode String
- 20. Valid Parentheses
- 119. Pascal's Triangle II
- 726. Number of Atoms

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
