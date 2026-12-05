# 42. Trapping Rain Water

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Two Pointers |
| **Pattern** | Two Pointers |
| **LeetCode** | [Open problem](https://leetcode.com/problems/trapping-rain-water/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given `n` non-negative integers representing an elevation map where the width of each bar is `1`, compute how much water it can trap after raining.

 

**Example 1:**

```
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
```

**Example 2:**

```
Input: height = [4,2,0,3,2,5]
Output: 9
```

 

**Constraints:**

	- `n == height.length`

	- `1 <= n <= 2 * 10^4`

	- `0 <= height[i] <= 10^5`

---

## Brute Force

For each index compute left max and right max by scanning the whole array, then water = min(leftMax,rightMax)-height[i]; O(n^2) time, O(1) extra space.

## Intuition

The water above a bar is limited by the **higher wall on its left** and the **higher wall on its right**. By moving two pointers from both ends we can keep track of the current maximums and decide which side limits the water, allowing a single pass.

## Optimal Approach

Use the **two‑pointer** technique with two indices moving inward while maintaining **leftMax** and **rightMax**. The side with the smaller current height determines the trapped water at that position.

## Step-by-Step Algorithm

1. Initialize left=0, right=n-1, leftMax=0, rightMax=0, ans=0.
2. While left<right:
3. If height[left] < height[right]: update leftMax = max(leftMax, height[left]); add leftMax - height[left] to ans; left+=1; else: update rightMax = max(rightMax, height[right]); add rightMax - height[right] to ans; right-=1;
4. Return ans.

## Dry Run

- height=[0,1,0,2,1,0,1,3,2,1,2,1]
- Start l=0,r=11,lMax=0,rMax=0,ans=0
- h[l]=0<h[r]=1 → lMax=0, ans+=0, l=1
- h[l]=1>=h[r]=1 → rMax=1, ans+=0, r=10
- h[l]=1<h[r]=2 → lMax=1, ans+=0, l=2
- h[l]=0<h[r]=2 → lMax=1, ans+=1-0=1, l=3
- h[l]=2>=h[r]=2 → rMax=2, ans+=0, r=9
- h[l]=2>h[r]=1 → rMax=2, ans+=2-1=1, r=8
- h[l]=2>h[r]=2 → rMax=2, ans+=0, r=7
- h[l]=2<h[r]=3 → lMax=2, ans+=0, l=4
- h[l]=1<h[r]=3 → lMax=2, ans+=2-1=1, l=5
- h[l]=0<h[r]=3 → lMax=2, ans+=2-0=2, l=6
- h[l]=1<h[r]=3 → lMax=2, ans+=2-1=1, l=7
- Loop ends, ans=6

---

## Code

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n < 3:
            return 0
        left, right = 0, n - 1
        left_max, right_max = 0, 0
        ans = 0
        while left < right:
            if height[left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    ans += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    ans += right_max - height[right]
                right -= 1
        return ans
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is visited at most once by the two pointers. |
| **Space** | `O(1)` | Only a few integer variables are used regardless of input size. |

## Edge Cases

- Single element array
- All heights equal
- Monotonically increasing or decreasing heights
- Very large height values

---

## Interview Tips

- Explain the **leftMax/rightMax** invariant before coding
- Show how the smaller side determines the water bound
- Mention that the two‑pointer scan is equivalent to precomputing prefix/suffix maxima but saves space
- Check for empty or single‑element input early

## Follow-up Questions

- Can you solve it using a stack and achieve O(n) time?
- How would you modify the algorithm for a 2‑D elevation map?
- What if the width of each bar is not 1?

## Key Takeaways

- Maintain **running maximums** from both ends
- When two pointers move inward, the side with the smaller current height is the **limiting factor** for water
- Two‑pointer scans can replace extra prefix/suffix arrays to achieve **O(1) space**

## Related Problems

- Trapping Rain Water II
- Container With Most Water
- Product of Array Except Self
- Maximum Subarray

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
