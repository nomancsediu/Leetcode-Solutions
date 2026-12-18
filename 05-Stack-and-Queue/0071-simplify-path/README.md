# 71. Simplify Path

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/simplify-path/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an absolute path for a Unix-style file system, which always begins with a slash `'/'`. Your task is to transform this absolute path into its **simplified canonical path**.

The rules of a Unix-style file system are as follows:

	- A single period `'.'` represents the current directory.

	- A double period `'..'` represents the previous/parent directory.

	- Multiple consecutive slashes such as `'//'` and `'///'` are treated as a single slash `'/'`.

	- Any sequence of periods that does **not match** the rules above should be treated as a **valid directory or** **file ****name**. For example, `'...' `and `'....'` are valid directory or file names.

The simplified canonical path should follow these rules:

	- The path must start with a single slash `'/'`.

	- Directories within the path must be separated by exactly one slash `'/'`.

	- The path must not end with a slash `'/'`, unless it is the root directory.

	- The path must not have any single or double periods (`'.'` and `'..'`) used to denote current or parent directories.

Return the **simplified canonical path**.

 

**Example 1:**

**Input:** path = "/home/"

**Output:** "/home"

**Explanation:**

The trailing slash should be removed.

**Example 2:**

**Input:** path = "/home//foo/"

**Output:** "/home/foo"

**Explanation:**

Multiple consecutive slashes are replaced by a single one.

**Example 3:**

**Input:** path = "/home/user/Documents/../Pictures"

**Output:** "/home/user/Pictures"

**Explanation:**

A double period `".."` refers to the directory up a level (the parent directory).

**Example 4:**

**Input:** path = "/../"

**Output:** "/"

**Explanation:**

Going one level up from the root directory is not possible.

**Example 5:**

**Input:** path = "/.../a/../b/c/../d/./"

**Output:** "/.../b/d"

**Explanation:**

`"..."` is a valid name for a directory in this problem.

 

**Constraints:**

	- `1 <= path.length <= 3000`

	- `path` consists of English letters, digits, period `'.'`, slash `'/'` or `'_'`.

	- `path` is a valid absolute Unix path.

---

## Brute Force

Split the path by '/' and rebuild by handling each component with nested loops, which can lead to O(n^2) when repeatedly removing elements from a list.

## Intuition

By treating each directory name as a token, we can **push** valid names onto a stack and **pop** when encountering "..". This naturally discards ".." and "." while preserving order, giving a linear‑time solution.

## Optimal Approach

Use a **stack** to store directory names while scanning the path token by token. Skip empty tokens and ".", pop for "..", and push any other token as a legitimate directory or file name.

## Step-by-Step Algorithm

1. Split the input string by '/' to obtain tokens.
2. Iterate over each token: if it is empty or "." → continue; if it is ".." → pop from stack if not empty; otherwise push the token onto the stack.
3. After processing all tokens, join the stack elements with '/' and prepend a leading '/' to form the canonical path.
4. If the stack is empty, return "/" as the root path.

## Dry Run

- Input: "/.../a/../b/c/../d/./"
- Tokens: ["","...","a","..","b","c","..","d",".",""]
- Stack progression: [] → ["..."] → ["...","a"] → ["..."] (".." pops "a") → ["...","b"] → ["...","b","c"] → ["...","b"] (".." pops "c") → ["...","b","d"] → ["...","b","d"] (".") → final stack ["...","b","d"]
- Result: "/.../b/d"

---

## Code

```python
class Solution:
    def simplifyPath(self, path: str) -> str:
        # Split by '/' to get all components; empty strings represent extra slashes
        parts = path.split('/')
        stack = []
        for part in parts:
            if part == '' or part == '.':
                # ignore empty and current directory tokens
                continue
            if part == '..':
                # go up one level if possible
                if stack:
                    stack.pop()
            else:
                # valid directory or file name (including names like '...')
                stack.append(part)
        # Reconstruct the canonical path
        return '/' + '/'.join(stack) if stack else '/'
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is examined once while splitting and iterating. |
| **Space** | `O(n)` | The stack may store up to all valid directory names, which is at most proportional to the input length. |

## Edge Cases

- Path is just "/"
- Path contains only ".." components like "/../.."
- Multiple consecutive slashes
- Directory names that are just periods longer than two (e.g., "...")
- Trailing slash

---

## Interview Tips

- Clarify handling of ".." at root – it should stay at root.
- Mention that splitting by '/' yields empty strings for leading, trailing, or consecutive slashes, which we simply ignore.
- Explain why a stack naturally models the directory hierarchy.
- State the time and space complexities explicitly.

## Follow-up Questions

- How would you modify the solution to handle relative paths?
- Can you solve it without using extra space (in‑place) by manipulating the string?
- What if the filesystem also supports symbolic links like "->"?

## Key Takeaways

- **Stack** is ideal for problems that require backtracking or undoing recent actions.
- Treat the input as a stream of **tokens** and handle each case in O(1) per token.
- Always normalize input (e.g., collapse multiple delimiters) before processing.

## Related Problems

- 71. Simplify Path
- 84. Largest Rectangle in Histogram
- 150. Evaluate Reverse Polish Notation
- 232. Implement Queue using Stacks

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
