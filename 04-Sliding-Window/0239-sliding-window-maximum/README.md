# 239. Sliding Window Maximum

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Sliding Window |
| **Pattern** | Deque (Monotonic Queue) |
| **LeetCode** | [Open problem](https://leetcode.com/problems/sliding-window-maximum/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are given an array of integers `nums`, there is a sliding window of size `k` which is moving from the very left of the array to the very right. You can only see the `k` numbers in the window. Each time the sliding window moves right by one position.

Return the max sliding window.

 

**Example 1:**

```
Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
Explanation: 
Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7
```

**Example 2:**

```
Input: nums = [1], k = 1
Output: [1]
```

 

**Constraints:**

	- `1 <= nums.length <= 10^5`

	- `-10^4 <= nums[i] <= 10^4`

	- `1 <= k <= nums.length`

---

## Brute Force

For each window compute the maximum by scanning k elements, giving O(n·k) time.

## Intuition

Maintain a data structure that always keeps the **largest element at the front** while discarding elements that are out of the current window; this lets us retrieve the max in O(1).

## Optimal Approach

Use a **monotonic decreasing deque** that stores indices of elements; it supports O(1) insertion, removal, and max retrieval.

## Step-by-Step Algorithm

1. Initialize an empty deque and an empty result list.
2. Iterate over the array with index i: 1) Remove indices from the front if they are outside the window (i‑k). 2) Pop indices from the back while nums[i] is greater than nums[deque[-1]] to keep the deque decreasing. 3) Append i to the deque. 4) When i >= k‑1, append nums[deque[0]] to the result as the current window maximum.

## Dry Run

- nums=[1,3,-1,-3,5,3,6,7], k=3
- i=0: deque=[0]
- i=1: pop 0 (1<3), deque=[], append 1 → deque=[1]
- i=2: append 2 → deque=[1,2]; i>=2 output nums[1]=3
- i=3: remove out‑of‑range (none), pop back while -3> -1? no, append 3 → deque=[1,2,3]; output nums[1]=3
- i=4: remove index 1 (out of window) → deque=[2,3]; pop back while 5> -3 and 5> -1 → remove 3,2; append 4 → deque=[4]; output nums[4]=5
- i=5: remove out‑of‑range none, pop back while 3>5? no, append 5 → deque=[4,5]; output nums[4]=5
- i=6: remove out‑of‑range none, pop back while 6>3 remove 5, then 6>5 remove 4, append 6 → deque=[6]; output nums[6]=6
- i=7: remove out‑of‑range none, pop back while 7>6 remove 6, append 7 → deque=[7]; output nums[7]=7

---

## Code

```python
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        dq = deque()  # stores indices, values are decreasing
        res = []
        for i, num in enumerate(nums):
            # Remove indices that are out of the current window
            if dq and dq[0] <= i - k:
                dq.popleft()
            # Maintain decreasing order: discard smaller values
            while dq and nums[dq[-1]] < num:
                dq.pop()
            dq.append(i)
            # Window is ready, record the max (front of deque)
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each index is added and removed at most once from the deque. |
| **Space** | `O(k)` | The deque holds at most k indices at any time. |

## Edge Cases

- k equals 1 (output is the original array)
- k equals length of nums (output single max)
- All numbers equal
- Negative numbers

---

## Interview Tips

- Explain why a plain queue fails (cannot drop smaller elements) and why the deque remains monotonic
- Mention that we store indices, not values, to know when an element leaves the window
- State the amortized O(1) cost of each operation

## Follow-up Questions

- Can you solve it with a segment tree or heap and discuss trade‑offs?
- What if we need the sum of each window instead of the max?
- How would you modify the solution for a sliding minimum?

## Key Takeaways

- **Monotonic deque** gives O(1) window max/min queries
- Amortized analysis: each element is pushed and popped at most once
- Storing indices lets you efficiently discard out‑of‑range elements

## Related Problems

- 239. Sliding Window Maximum
- 239. Sliding Window Minimum (LeetCode 239 variant)
- 862. Shortest Subarray with Sum at Least K
- 567. Permutation in String

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
