# 38. Count and Say

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Iterative construction with run-length encoding |
| **LeetCode** | [Open problem](https://leetcode.com/problems/count-and-say/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

The **count-and-say** sequence is a sequence of digit strings defined by the recursive formula:

	- `countAndSay(1) = "1"`

	- `countAndSay(n)` is the run-length encoding of `countAndSay(n - 1)`.

Run-length encoding (RLE) is a string compression method that works by replacing each maximal group of consecutive identical characters with the concatenation of the length of the group followed by the character itself. For example, to compress the string `"3322251"` we replace `"33"` with `"23"`, replace `"222"` with `"32"`, replace `"5"` with `"15"`, and replace `"1"` with `"11"`. Thus the compressed string becomes `"23321511"`.

Given a positive integer `n`, return the `n^th` element of the **count-and-say** sequence.

 

**Example 1:**

**Input:** n = 4

**Output:** "1211"

**Explanation:**

```
countAndSay(1) = "1"
countAndSay(2) = RLE of "1" = "11"
countAndSay(3) = RLE of "11" = "21"
countAndSay(4) = RLE of "21" = "1211"
```

**Example 2:**

**Input:** n = 1

**Output:** "1"

**Explanation:**

This is the base case.

 

**Constraints:**

	- `1 <= n <= 30`

 

**Follow up:** Could you solve it iteratively?

---

## Brute Force

Generate each term by repeatedly scanning the previous string and building the new one using nested loops, resulting in O(n * length) time where length grows exponentially.

## Intuition

The sequence is built by **reading off** the previous term; each iteration only needs a single linear pass over the current string to produce the next, so we can construct it iteratively without recursion.

## Optimal Approach

Use **iteration** and **two‑pointer** style scanning to count consecutive identical digits and append count+digit to a builder string for each group.

## Step-by-Step Algorithm

1. **Initialize** result = "1" for n = 1.
2. For each i from 2 to n:
3.  Set a pointer j = 0 and an empty builder.
4.  While j < len(result):
5.   Count how many identical characters start at j (increment a counter and j).
6.   Append str(count) + result[j-1] to the builder.
7.  Replace result with the builder string.
8. Return result after the loop.

## Dry Run

- n=4:
- i=1: result="1"
- i=2: scan "1" → count=1, char='1' → builder="11"; result="11"
- i=3: scan "11" → count=2, char='1' → builder="21"; result="21"
- i=4: scan "21" → count=1, char='2' → builder="12"; then count=1, char='1' → builder="1211"; result="1211"

---

## Code

```python
class Solution:
    def countAndSay(self, n: int) -> str:
        # Base case
        result = "1"
        # Build terms iteratively from 2 to n
        for _ in range(2, n + 1):
            builder = []
            i = 0
            while i < len(result):
                count = 1
                # Count consecutive identical digits
                while i + 1 < len(result) and result[i] == result[i + 1]:
                    i += 1
                    count += 1
                # Append count and the digit
                builder.append(str(count))
                builder.append(result[i])
                i += 1
            result = "".join(builder)
        return result
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n * L)` | Each of the n iterations processes the current string of length L_i once; total work is proportional to the sum of lengths, which is bounded by O(n * L_max). |
| **Space** | `O(L)` | Only the current term and a temporary builder are stored, both linear in the length of the term. |

## Edge Cases

- n = 1 (base case)
- Maximum n = 30 (still fits in memory)
- All digits are the same for early terms

---

## Interview Tips

- State the base case clearly before the loop.
- Explain why a single pass is sufficient for each term.
- Mention that recursion would cause extra stack overhead, so iteration is preferred.

## Follow-up Questions

- Can you generate the sequence on the fly without storing the whole string?
- What is the length growth rate of the n-th term?
- How would you adapt the solution for a different alphabet (e.g., letters)?

## Key Takeaways

- **Iterative RLE** is a common pattern for building strings step by step.
- A **single linear scan** can replace nested loops when processing groups of identical elements.
- Keep track of **previous state only** to achieve O(1) extra space.

## Related Problems

- LeetCode 38: Count and Say
- LeetCode 443: String Compression
- LeetCode 151: Reverse Words in a String
- LeetCode 284: Peeking Iterator

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
