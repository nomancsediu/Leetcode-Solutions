# 84. Largest Rectangle in Histogram

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Stack and Queue |
| **Pattern** | Monotonic Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/largest-rectangle-in-histogram/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an array of integers `heights` representing the histogram's bar height where the width of each bar is `1`, return the area of the largest rectangle in the histogram.

 

**Example 1:**

```
Input: heights = [2,1,5,6,2,3]
Output: 10
Explanation: The above is a histogram where width of each bar is 1.
The largest rectangle is shown in the red area, which has an area = 10 units.
```

**Example 2:**

```
Input: heights = [2,4]
Output: 4
```

 

**Constraints:**

	- `1 <= heights.length <= 10^5`

	- `0 <= heights[i] <= 10^4`

---

## Brute Force

For each bar, expand left and right until a shorter bar is found, computing area; O(n^2) in worst case.

## Intuition

The **largest rectangle** for a bar is determined by the nearest smaller bar on its left and right. By maintaining a **monotonic increasing stack**, we can find these boundaries in linear time.

## Optimal Approach

Use a **monotonic increasing stack** to store indices of bars; when a lower height appears, pop and compute area with the popped bar as the smallest height.

## Step-by-Step Algorithm

1. Initialize an empty stack and push a sentinel index -1.
2. Iterate over each index i in heights; while the current height is less than the height at the stack's top, pop the top index, compute width as i - stack[-1] - 1, and update max area.
3. After the loop, pop remaining indices in the stack, using the length of heights as the right boundary to compute areas.
4. Return the maximum area found.

## Dry Run

- heights=[2,1,5,6,2,3]; stack=[-1]; i=0 h=2 -> push 0; stack=[-1,0]
- i=1 h=1 -> pop 0, height=2, width=1-(-1)-1=1, area=2; max=2; push 1; stack=[-1,1]
- i=2 h=5 -> push 2; stack=[-1,1,2]
- i=3 h=6 -> push 3; stack=[-1,1,2,3]
- i=4 h=2 -> pop 3 height=6 width=4-2-1=1 area=6 max=6; pop 2 height=5 width=4-1-1=2 area=10 max=10; push 4; stack=[-1,1,4]
- i=5 h=3 -> push 5; stack=[-1,1,4,5]
- end loop -> pop 5 height=3 width=6-4-1=1 area=3; pop 4 height=2 width=6-1-1=4 area=8; pop 1 height=1 width=6-(-1)-1=6 area=6; final max=10

---

## Code

```python
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Append a sentinel height 0 to flush remaining bars
        heights.append(0)
        stack = [-1]  # stack holds indices, -1 is sentinel for width calculation
        max_area = 0
        for i, h in enumerate(heights):
            # While current height is less than height at stack top, compute area
            while stack[-1] != -1 and h < heights[stack[-1]]:
                height = heights[stack.pop()]
                width = i - stack[-1] - 1  # distance between current index and new top
                max_area = max(max_area, height * width)
            stack.append(i)
        return max_area
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each index is pushed and popped at most once. |
| **Space** | `O(n)` | The stack holds at most n indices plus sentinel. |

## Edge Cases

- All heights are zero
- Single bar
- Increasing heights
- Decreasing heights

---

## Interview Tips

- Explain why a monotonic stack gives nearest smaller elements in O(1) amortized time.
- Mention adding a sentinel to avoid empty‑stack checks.
- Clarify handling of remaining stack after the main loop.
- Discuss integer overflow not an issue in Python.

## Follow-up Questions

- Can you adapt the solution to compute the largest rectangle in a binary matrix?
- What if the bar widths are not uniform?
- How would you modify it to return the rectangle coordinates?

## Key Takeaways

- **Monotonic Stack** efficiently finds nearest smaller elements.
- Transform a 2‑D problem into repeated 1‑D histogram calculations.
- Push a sentinel to simplify boundary conditions.

## Related Problems

- Trapping Rain Water
- Maximal Rectangle
- Sliding Window Maximum
- Largest Rectangle in a Binary Matrix

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
