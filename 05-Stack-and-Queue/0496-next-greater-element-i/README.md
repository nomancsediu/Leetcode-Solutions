# 496. Next Greater Element I

| | |
|---|---|
| **Difficulty** | Easy |
| **Topic** | Stack and Queue |
| **Pattern** | Monotonic Stack |
| **LeetCode** | [Open problem](https://leetcode.com/problems/next-greater-element-i/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

The **next greater element** of some element `x` in an array is the **first greater** element that is **to the right** of `x` in the same array.

You are given two **distinct 0-indexed** integer arrays `nums1` and `nums2`, where `nums1` is a subset of `nums2`.

For each `0 <= i < nums1.length`, find the index `j` such that `nums1[i] == nums2[j]` and determine the **next greater element** of `nums2[j]` in `nums2`. If there is no next greater element, then the answer for this query is `-1`.

Return an array `ans` of length `nums1.length` such that `ans[i]` is the **next greater element** as described above.

 

**Example 1:**

```
Input: nums1 = [4,1,2], nums2 = [1,3,4,2]
Output: [-1,3,-1]
Explanation: The next greater element for each value of nums1 is as follows:
- 4 is underlined in nums2 = [1,3,4,2]. There is no next greater element, so the answer is -1.
- 1 is underlined in nums2 = [1,3,4,2]. The next greater element is 3.
- 2 is underlined in nums2 = [1,3,4,2]. There is no next greater element, so the answer is -1.
```

**Example 2:**

```
Input: nums1 = [2,4], nums2 = [1,2,3,4]
Output: [3,-1]
Explanation: The next greater element for each value of nums1 is as follows:
- 2 is underlined in nums2 = [1,2,3,4]. The next greater element is 3.
- 4 is underlined in nums2 = [1,2,3,4]. There is no next greater element, so the answer is -1.
```

 

**Constraints:**

	- `1 <= nums1.length <= nums2.length <= 1000`

	- `0 <= nums1[i], nums2[i] <= 10^4`

	- All integers in `nums1` and `nums2` are **unique**.

	- All the integers of `nums1` also appear in `nums2`.

 

**Follow up:** Could you find an `O(nums1.length + nums2.length)` solution?

---

## Brute Force

For each element in nums1, scan nums2 to the right to find the first greater element, giving O(m*n) time where m=|nums1| and n=|nums2|.

## Intuition

The **next greater element** for every position in nums2 can be pre‑computed in a single left‑to‑right pass using a **monotonic decreasing stack**. Once we know the mapping from a value to its next greater, answering each query in nums1 becomes a constant‑time **hash map lookup**.

## Optimal Approach

We use a **monotonic decreasing stack** to process nums2 and a **hash map** to store value → next greater relationships.

## Step-by-Step Algorithm

1. Initialize an empty stack and an empty dictionary `next_greater`.
2. Iterate over each number `x` in nums2: while the stack is non‑empty and `x` > stack.top, pop `y` and set `next_greater[y]=x`. Then push `x` onto the stack.
3. After the loop, any remaining elements in the stack have no greater element; set their mapping to -1.
4. For each element `v` in nums1, retrieve `next_greater[v]` (default -1) and append to the answer list.

## Dry Run

- nums2 = [1,3,4,2]
- stack=[], next_greater={}
- x=1 → stack=[1]
- x=3 → pop 1, next_greater[1]=3; stack=[3]
- x=4 → pop 3, next_greater[3]=4; stack=[4]
- x=2 → stack=[4,2] (2 not >4)
- End loop → set next_greater[4]=-1, next_greater[2]=-1
- Now nums1=[4,1,2] → answers [-1,3,-1]

---

## Code

```python
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Compute next greater for every value in nums2
        next_greater = {}
        stack = []  # monotonic decreasing stack of values
        for x in nums2:
            while stack and x > stack[-1]:
                prev = stack.pop()
                next_greater[prev] = x
            stack.append(x)
        # Remaining elements have no greater element
        while stack:
            next_greater[stack.pop()] = -1
        # Build answer for nums1 using the precomputed map
        return [next_greater.get(v, -1) for v in nums1]
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is pushed and popped at most once while scanning nums2. |
| **Space** | `O(n)` | The stack and dictionary store at most n entries where n = len(nums2). |

## Edge Cases

- nums1 and nums2 contain a single element
- All elements are in decreasing order → all answers -1
- All elements are in increasing order → each answer is the next element

---

## Interview Tips

- State the brute‑force baseline before introducing the stack optimization
- Explain why the stack remains monotonic decreasing and how that guarantees the first greater to the right
- Mention handling of elements with no greater element by defaulting to -1
- Clarify that the hash map provides O(1) query for each nums1 element

## Follow-up Questions

- Can you modify the solution to return the index of the next greater element instead of its value?
- How would you adapt the algorithm if nums2 could contain duplicates?
- What if we need the next greater element to the left instead of the right?

## Key Takeaways

- **Monotonic Stack** efficiently solves next‑greater‑element style problems in linear time
- Combine a stack with a **hash map** to answer multiple queries after a single pass
- Each element is processed at most twice (push and pop), giving O(n) overall

## Related Problems

- Next Greater Element II
- Daily Temperatures
- Car Fleet
- Find the Largest Rectangle in Histogram

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
