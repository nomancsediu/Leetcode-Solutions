# 503. Next Greater Element II

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Stack and Queue |
| **Pattern** | Monotonic Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/next-greater-element-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given a circular integer array `nums` (i.e., the next element of `nums[nums.length - 1]` is `nums[0]`), return the **next greater number** for every element in `nums`.

The **next greater number** of a number `x` is the first greater number to its traversing-order next in the array, which means you could search circularly to find its next greater number. If it doesn't exist, return `-1` for this number.

 

**Example 1:**

```
Input: nums = [1,2,1]
Output: [2,-1,2]
Explanation: The first 1's next greater number is 2; 
The number 2 can't find next greater number. 
The second 1's next greater number needs to search circularly, which is also 2.
```

**Example 2:**

```
Input: nums = [1,2,3,4,3]
Output: [2,3,4,-1,4]
```

 

**Constraints:**

	- `1 <= nums.length <= 10^4`

	- `-10^9 <= nums[i] <= 10^9`

---

## Brute Force

For each element scan forward up to n elements circularly to find the next greater, resulting in O(n^2) time.

## Intuition

Because we need the *first* greater element to the right in a circular array, we can process the array twice and keep a **decreasing stack** of indices whose next greater hasn't been found yet. When a larger value appears, it resolves all smaller values on the stack.

## Optimal Approach

Use a **monotonic decreasing stack** while iterating the array twice (2·n steps). The stack stores indices whose next greater element is still unknown.

## Step-by-Step Algorithm

1. Initialize result array with -1 for all positions and an empty stack.
2. Iterate i from 0 to 2·n‑1 (use i % n to get the circular index).
3. While stack is not empty and nums[current] > nums[stack.top], pop index j and set result[j] = nums[current].
4. If i < n, push i onto the stack (only first pass indices are candidates).
5. After the loop, any index left in the stack keeps -1 as its result.

## Dry Run

- nums=[1,2,1]; n=3; result=[-1,-1,-1]; stack=[]
- i=0 cur=0 val=1 → push 0 → stack=[0]
- i=1 cur=1 val=2 → 2>nums[0]=1 → pop 0, result[0]=2; stack empty; push 1 → stack=[1]
- i=2 cur=2 val=1 → 1<=nums[1]=2 → push 2 → stack=[1,2]
- i=3 cur=0 val=1 → 1<=nums[2]=1 → no pop
- i=4 cur=1 val=2 → 2>nums[2]=1 → pop 2, result[2]=2; 2>nums[1]=2? no; loop ends; final result=[2,-1,2]

---

## Code

```python
class Solution:
    def nextGreaterElements(self, nums):
        n = len(nums)
        res = [-1] * n
        stack = []  # stores indices with decreasing values
        for i in range(2 * n):
            cur = i % n
            # Resolve elements that have a next greater element now
            while stack and nums[cur] > nums[stack[-1]]:
                idx = stack.pop()
                res[idx] = nums[cur]
            # Only push indices from the first traversal
            if i < n:
                stack.append(cur)
        return res
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each index is pushed and popped at most once over the 2n iterations. |
| **Space** | `O(n)` | The stack may hold up to n indices in the worst case. |

## Edge Cases

- Single element array
- All elements equal
- Strictly decreasing array
- Strictly increasing array

---

## Interview Tips

- Clarify that the array is circular and we can simulate it by iterating twice.
- Explain why we only push indices from the first pass to avoid duplicate work.
- Mention that the stack stores indices, not values, to write results back directly.
- State the time/space complexity clearly.

## Follow-up Questions

- Can you modify the algorithm to return the distance to the next greater element?
- How would you handle the problem if you needed the next greater element to the left instead of the right?
- What if the input size is up to 10^6 – would the same approach still be optimal?

## Key Takeaways

- **Monotonic stack** efficiently finds next greater/smaller relationships in linear time.
- Processing a circular array can be done by **iterating twice** and using modulo indexing.
- Push only during the first pass to keep the stack size bounded by n.

## Related Problems

- Next Greater Element I
- Daily Temperatures
- Sliding Window Maximum
- Find the Next Greater Number With Same Digits

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
