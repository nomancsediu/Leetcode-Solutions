# 41. First Missing Positive

| | |
|---|---|
| **Difficulty** | Hard |
| **Topic** | Array and Hashing |
| **Pattern** | Cyclic Sort / Index Placement |
| **LeetCode** | [Open problem](https://leetcode.com/problems/first-missing-positive/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Given an unsorted integer array `nums`. Return the smallest positive integer that is not present in `nums`.

You must implement an algorithm that runs in `O(n)` time and uses `O(1)` auxiliary space.

 

**Example 1:**

```
Input: nums = [1,2,0]
Output: 3
Explanation: The numbers in the range [1,2] are all in the array.
```

**Example 2:**

```
Input: nums = [3,4,-1,1]
Output: 2
Explanation: 1 is in the array but 2 is missing.
```

**Example 3:**

```
Input: nums = [7,8,9,11,12]
Output: 1
Explanation: The smallest positive integer 1 is missing.
```

 

**Constraints:**

	- `1 <= nums.length <= 10^5`

	- `-2^31 <= nums[i] <= 2^31 - 1`

---

## Brute Force

Use a hash set to store all numbers and then iterate from 1 upward until a missing integer is found; O(n) time but O(n) extra space.

## Intuition

The answer must be in the range [1, n+1] where n is the array length. By placing each valid positive number k (1 ≤ k ≤ n) at index k‑1 we can later scan for the first index that does not contain the correct value, which directly gives the missing positive.

## Optimal Approach

We use **Cyclic Sort** (also called **index placement**) to rearrange the array in‑place so that each number k lands at position k‑1 when possible, achieving O(n) time and O(1) extra space.

## Step-by-Step Algorithm

1. Iterate i from 0 to n‑1.
2. While nums[i] is in the range [1, n] and nums[i] is not already at its correct position (nums[i] != nums[nums[i]-1]), swap nums[i] with nums[nums[i]-1] to place it correctly.
3. If the current element is out of range or already correctly placed, move to the next index.
4. After the first pass, scan the array from left to right; the first index i where nums[i] != i+1 indicates the missing positive i+1.
5. If all positions are correct, return n+1.

## Dry Run

- Input [3,4,-1,1], n=4
- i=0, nums[0]=3 → swap with nums[2] → [-1,4,3,1]
- i=0, nums[0]=-1 out of range → i=1
- i=1, nums[1]=4 → swap with nums[3] → [-1,1,3,4]
- i=1, nums[1]=1 → swap with nums[0] → [1,-1,3,4]
- i=1 now -1 out of range → i=2
- i=2, nums[2]=3 already at correct spot → i=3
- i=3, nums[3]=4 correct → end loop
- Scan: index0=1 ok, index1=-1 !=2 → answer 2

---

## Code

```python
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        while i < n:
            cur = nums[i]
            # Check if cur is in the correct range and not already in the right place
            if 1 <= cur <= n and nums[cur - 1] != cur:
                # Swap cur to its correct position at index cur-1
                nums[i], nums[cur - 1] = nums[cur - 1], nums[i]
                # Do not increment i, need to re-evaluate the new nums[i]
            else:
                i += 1
        # After placement, the first index where value is wrong gives the answer
        for idx in range(n):
            if nums[idx] != idx + 1:
                return idx + 1
        return n + 1
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is swapped at most once, giving linear work. |
| **Space** | `O(1)` | Sorting is done in‑place, only a few extra variables are used. |

## Edge Cases

- Array contains only negatives
- Array contains all numbers 1..n
- Single element array
- Large numbers far beyond n

---

## Interview Tips

- Explain why the answer lies in [1, n+1] before coding
- Mention that each swap puts at least one element in its final place, guaranteeing O(n)
- Clarify handling of duplicates and out‑of‑range values during swaps
- After the algorithm, verify with a quick linear scan to return n+1 when needed

## Follow-up Questions

- Can you adapt the solution to return the list of missing positives up to k?
- What if you are allowed O(n) extra space – would a hash set be simpler?
- How would the algorithm change for a read‑only array?

## Key Takeaways

- **Cyclic Sort** is ideal when elements should map to indices in a bounded range
- In‑place rearrangement can replace extra hash structures for O(1) space
- The missing positive must be ≤ n+1 for an array of length n

## Related Problems

- Find All Numbers Disappeared in an Array
- Missing Number
- Find the Duplicate Number

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
