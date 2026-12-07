# 67. Add Binary

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Strings |
| **Pattern** | Two Pointers (from right to left) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/add-binary/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given two binary strings `a` and `b`, return their sum as a binary string.

 

**Example 1:**

```
Input: a = "11", b = "1"
Output: "100"
```
**Example 2:**

```
Input: a = "1010", b = "1011"
Output: "10101"
```

 

**Constraints:**

	- `1 <= a.length, b.length <= 10^4`

	- `a` and `b` consist only of `'0'` or `'1'` characters.

	- Each string does not contain leading zeros except for the zero itself.

---

## Brute Force

Add the two binary numbers by converting them to integers, sum, and convert back to binary; O(n) time for conversion but uses big‑integer arithmetic and extra space

## Intuition

The sum of two binary strings can be computed digit by digit from the least significant bit, keeping a **carry** just like elementary addition. By moving two pointers from the end of each string we always know the next bits to add, so we never need to reverse the strings or use extra containers for intermediate results.

## Optimal Approach

Use **two‑pointer** traversal from the end of the strings while maintaining a **carry** variable. Append each computed bit to a result list and finally reverse it to obtain the answer.

## Step-by-Step Algorithm

1. Initialize i = len(a)-1, j = len(b)-1, carry = 0, and an empty list res.
2. While i >= 0 or j >= 0 or carry: compute sum = carry plus (a[i] if i>=0 else 0) plus (b[j] if j>=0 else 0).
3. Append (sum % 2) as a character to res and update carry = sum // 2.
4. Decrement i and j accordingly.
5. After the loop, reverse res and join to form the output string.

## Dry Run

- a="1010", b="1011"
- i=3,j=3,carry=0 → sum=0+0+1=1 → res=['1'],carry=0
- i=2,j=2 → sum=1+1+0=2 → res=['1','0'],carry=1
- i=1,j=1 → sum=0+0+1=1 → res=['1','0','1'],carry=0
- i=0,j=0 → sum=1+1+0=2 → res=['1','0','1','0'],carry=1
- i=-1,j=-1,carry=1 → sum=1 → res=['1','0','1','0','1'],carry=0
- Reverse → "10101"

---

## Code

```python
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(a[i]) - ord('0')
                i -= 1
            if j >= 0:
                total += ord(b[j]) - ord('0')
                j -= 1
            # current bit is total % 2, new carry is total // 2
            res.append(str(total % 2))
            carry = total // 2
        # reverse the collected bits to form the final binary string
        return ''.join(reversed(res))
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each character is visited at most once |
| **Space** | `O(n)` | Result string of length at most max(len(a),len(b))+1 is stored |

## Edge Cases

- One string is empty (treated as "0")
- Both strings are "0"
- Different lengths, e.g., "1" and "1110"
- Final carry produces an extra leading '1'

---

## Interview Tips

- Clarify that you will add from least significant bit to avoid reversing the strings
- Mention handling of different lengths by treating missing bits as 0
- State the time and space complexity before coding
- If asked, discuss how to do it in‑place with a mutable list for O(1) extra space

## Follow-up Questions

- Can you implement the addition without using extra O(n) space?
- How would you modify the solution to add three binary strings?
- What if the inputs were extremely long (e.g., 10^6 bits) and you could only stream them?

## Key Takeaways

- **Two‑pointer** traversal from the end works for many digit‑wise problems
- Maintaining a **carry** is the core of binary/decimal addition
- Building the answer in reverse and then **reversing** avoids costly front insertions

## Related Problems

- Add Strings
- Multiply Strings
- Number of Steps to Reduce a Number to Zero
- Binary Number Complement

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
