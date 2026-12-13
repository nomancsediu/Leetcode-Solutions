# 219. Contains Duplicate II

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Sliding Window |
| **Pattern** | Hash Map sliding window |
| **LeetCode** | [Open problem](https://leetcode.com/problems/contains-duplicate-ii/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an integer array `nums` and an integer `k`, return `true` if there are two **distinct indices** `i` and `j` in the array such that `nums[i] == nums[j]` and `abs(i - j) <= k`.

 

**Example 1:**

```
Input: nums = [1,2,3,1], k = 3
Output: true
```

**Example 2:**

```
Input: nums = [1,0,1,1], k = 1
Output: true
```

**Example 3:**

```
Input: nums = [1,2,3,1,2,3], k = 2
Output: false
```

 

**Constraints:**

	- `1 <= nums.length <= 10^5`

	- `-10^9 <= nums[i] <= 10^9`

	- `0 <= k <= 10^5`

---

## Brute Force

Check all pairs of indices i<j and test if nums[i]==nums[j] and j-i<=k, which is O(n^2) time.

## Intuition

By keeping only the last k elements in a **hash set**, we can instantly know if the current value has appeared within the allowed distance. The set acts as a **sliding window** of size k, so any duplicate outside the window is irrelevant.

## Optimal Approach

Use a **hash set** as a sliding window of size at most k to record the values seen in the last k positions.

## Step-by-Step Algorithm

1. Initialize an empty set S.
2. Iterate over the array with index i:
3. If nums[i] is already in S, return true because a duplicate exists within distance k.
4. Add nums[i] to S.
5. If the window size exceeds k, remove nums[i‑k] from S to keep the window length ≤ k.
6. If the loop finishes without finding a duplicate, return false.

## Dry Run

- nums=[1,2,3,1], k=3
- i=0, S={}, 1 not in S → add 1 → S={1}
- i=1, S={1}, 2 not in S → add 2 → S={1,2}
- i=2, S={1,2}, 3 not in S → add 3 → S={1,2,3}
- i=3, S={1,2,3}, 1 in S → return true

---

## Code

```python
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Edge case: k == 0 means no two distinct indices can satisfy the condition
        if k == 0:
            return False
        window = set()
        for i, num in enumerate(nums):
            if num in window:
                return True
            window.add(num)
            # Keep the window size at most k
            if len(window) > k:
                # Remove the element that is now out of the k-range
                window.remove(nums[i - k])
        return False
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is added and possibly removed once, giving linear work. |
| **Space** | `O(k)` | The set stores at most k+1 elements at any time. |

## Edge Cases

- k=0 (always false)
- Array length 1
- All elements identical
- Negative numbers

---

## Interview Tips

- Clarify that i and j must be distinct and distance ≤k.
- Explain why we can discard elements older than k positions.
- Mention that a set gives O(1) average lookup, insertion, and deletion.
- If asked, discuss handling of large k relative to n.

## Follow-up Questions

- Can you solve it using a hash map that stores the last index of each value?
- What if we need to return the indices instead of just true/false?
- How would you modify the solution for a streaming input?

## Key Takeaways

- **Hash set as sliding window** efficiently tracks recent elements.
- **Window size constraint** translates to removing the element that falls out of range.
- **O(1) average operations** on a hash table give linear overall time.

## Related Problems

- Contains Duplicate I
- Sliding Window Maximum
- Longest Substring Without Repeating Characters
- Fruit Into Baskets

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
