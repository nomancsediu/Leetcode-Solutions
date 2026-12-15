# 904. Fruit Into Baskets

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Sliding Window |
| **Pattern** | Sliding Window with Hash Map |
| **LeetCode** | [Open problem](https://leetcode.com/problems/fruit-into-baskets/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

You are visiting a farm that has a single row of fruit trees arranged from left to right. The trees are represented by an integer array `fruits` where `fruits[i]` is the **type** of fruit the `i^th` tree produces.

You want to collect as much fruit as possible. However, the owner has some strict rules that you must follow:

	- You only have **two** baskets, and each basket can only hold a **single type** of fruit. There is no limit on the amount of fruit each basket can hold.

	- Starting from any tree of your choice, you must pick **exactly one fruit** from **every** tree (including the start tree) while moving to the right. The picked fruits must fit in one of your baskets.

	- Once you reach a tree with fruit that cannot fit in your baskets, you must stop.

Given the integer array `fruits`, return the **maximum** number of fruits you can pick.

 

**Example 1:**

```
Input: fruits = [1,2,1]
Output: 3
Explanation: We can pick from all 3 trees.
```

**Example 2:**

```
Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can pick from trees [1,2,2].
If we had started at the first tree, we would only pick from trees [0,1].
```

**Example 3:**

```
Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can pick from trees [2,3,2,2].
If we had started at the first tree, we would only pick from trees [1,2].
```

 

**Constraints:**

	- `1 <= fruits.length <= 10^5`

	- `0 <= fruits[i] < fruits.length`

---

## Brute Force

Check every possible subarray and verify it contains at most two distinct fruit types, which is O(n^2) time.

## Intuition

The longest valid segment is a contiguous window that contains **at most two distinct fruit types**. By expanding a right pointer and shrinking the left pointer only when a third type appears, we keep the window valid and can record its maximum length.

## Optimal Approach

Use a **two‑pointer sliding window** together with a **hash map** (or Counter) that stores the count of each fruit type inside the current window.

## Step-by-Step Algorithm

1. Initialize left=0, an empty hash map freq, and max_len=0.
2. Iterate right from 0 to n‑1, add fruits[right] to freq and increment its count.
3. While freq contains more than 2 keys, decrement freq[fruits[left]] and move left forward; remove the key when its count becomes 0.
4. Update max_len with the current window size (right‑left+1) after each iteration.

## Dry Run

- fruits=[0,1,2,2]
- right=0 add 0 → freq={0:1} size≤2 max=1
- right=1 add 1 → freq={0:1,1:1} size≤2 max=2
- right=2 add 2 → freq={0:1,1:1,2:1} >2 → shrink left: remove 0 → freq={0:0,1:1,2:1} delete 0, left=1 → size=2 max stays 2
- right=3 add 2 → freq={1:1,2:2} size≤2 window length=3 (indices 1‑3) max=3

---

## Code

```python
class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        # frequency map for fruit types inside the current window
        freq = {}
        left = 0
        max_len = 0
        for right, fruit in enumerate(fruits):
            freq[fruit] = freq.get(fruit, 0) + 1
            # shrink window until we have at most 2 distinct types
            while len(freq) > 2:
                left_fruit = fruits[left]
                freq[left_fruit] -= 1
                if freq[left_fruit] == 0:
                    del freq[left_fruit]
                left += 1
            # update answer
            max_len = max(max_len, right - left + 1)
        return max_len
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(n)` | Each element is added and removed from the map at most once. |
| **Space** | `O(1)` | The hash map holds at most three keys, i.e., constant extra space. |

## Edge Cases

- Array length 1
- All fruits same type
- Exactly two distinct types throughout
- Three distinct types appearing early

---

## Interview Tips

- Clarify that the baskets correspond to at most two distinct fruit types.
- Explain why a sliding window works: the optimal segment is contiguous.
- Mention handling of count decrement and key removal to keep the map size accurate.
- State the overall O(n) time and O(1) extra space.

## Follow-up Questions

- How would you modify the solution if you had K baskets instead of 2?
- Can you solve it without a hash map, using only variables?
- What if the trees were in a circle (wrap‑around)?

## Key Takeaways

- **Sliding window** is ideal for longest subarray with a constraint on distinct elements.
- A **frequency map** lets you track how many distinct types are inside the window.
- Maintain the invariant **"window contains ≤ 2 types"** and adjust pointers accordingly.

## Related Problems

- Longest Substring Without Repeating Characters
- Fruit Into Baskets (same problem)
- Subarrays with K Different Integers
- Maximum Size Subarray Sum Equals k

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
