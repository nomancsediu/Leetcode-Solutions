# 11. Container With Most Water

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/container-with-most-water/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `i^th` line are `(i, 0)` and `(i, height[i])`.

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

**Notice** that you may not slant the container.

 

**Example 1:**

```
Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
```

**Example 2:**

```
Input: height = [1,1]
Output: 1
```

 

**Constraints:**

	- `n == height.length`

	- `2 <= n <= 10^5`

	- `0 <= height[i] <= 10^4`

---

## Brute Force

Check every pair of lines, compute area, keep max; O(n^2) time, O(1) space

## Intuition

The area is limited by the shorter line and the distance between lines. By moving the pointer at the shorter line inward we may find a taller line that could increase the area, while moving the taller line would never improve the current width because the height is still limited by the shorter side.

## Optimal Approach

Use the **two‑pointer** technique: start with one pointer at the left end and one at the right end, then iteratively move the pointer pointing to the shorter line toward the centre while tracking the maximum area.

## Step-by-Step Algorithm

1. Initialize left=0, right=n-1, max_area=0.
2. While left < right: compute width = right‑left and height = min(height[left], height[right]); update max_area if width*height is larger.
3. If height[left] < height[right], increment left to potentially find a taller line; otherwise decrement right.
4. Return max_area after the loop ends.

## Dry Run

- height=[1,8,6,2,5,4,8,3,7]; left=0,right=8,area=1*8=8,max=8; left height<right height → left=1
- left=1,right=8,width=7,min=7,area=49,max=49; right height>left height → right=7
- left=1,right=7,width=6,min=3,area=18,max stays 49; right moves → right=6
- left=1,right=6,width=5,min=8,area=40,max stays 49; right moves → right=5
- left=1,right=5,width=4,min=4,area=16; right moves → right=4
- left=1,right=4,width=3,min=5,area=15; right moves → right=3
- left=1,right=3,width=2,min=2,area=4; right moves → right=2
- left=1,right=2,width=1,min=6,area=6; loop ends

---

## Code

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        max_area = 0
        while left < right:
            # width between the two lines
            width = right - left
            # height is limited by the shorter line
            if height[left] < height[right]:
                cur_area = width * height[left]
                max_area = max(max_area, cur_area)
                left += 1  # move shorter line inward
            else:
                cur_area = width * height[right]
                max_area = max(max_area, cur_area)
                right -= 1  # move shorter line inward
        return max_area
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is visited at most once by one of the pointers |
| **Space** | `O(1)` | Only a few integer variables are used |

## Edge Cases

- All heights are zero
- Array length is exactly 2
- Monotonically increasing or decreasing heights
- Very large n up to 10^5

---

## Interview Tips

- Explain why moving the taller pointer cannot improve the current area
- Mention that the algorithm is greedy but provably optimal due to the width decreasing each step
- State the time and space complexities clearly
- If asked, discuss how to handle integer overflow in other languages

## Follow-up Questions

- Can you modify the solution to return the indices of the two lines?
- What if the container could be tilted – how would the problem change?
- How would you adapt the algorithm for a streaming input where you cannot store the whole array?

## Key Takeaways

- **Two‑pointer** scanning from both ends is ideal for problems involving pairs with a monotonic constraint
- When the objective function depends on min/max of two values, moving the limiting side is the key
- Greedy shrink‑width while seeking larger heights yields linear time

## Related Problems

- Container With Most Water II
- Trapping Rain Water
- Maximum Area of Island
- Longest Substring Without Repeating Characters

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
