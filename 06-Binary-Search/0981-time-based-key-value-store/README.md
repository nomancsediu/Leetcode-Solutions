# 981. Time Based Key-Value Store

| | |
|---|---|
| **Difficulty** | Medium |
| **Topic** | Binary Search |
| **Pattern** | Binary Search on Sorted Timestamps |
| **LeetCode** | [Open problem](https://leetcode.com/problems/time-based-key-value-store/) |
| **Solution** | [solution.py](./solution.py) |

---

## Problem

Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the `TimeMap` class:

	- `TimeMap()` Initializes the object of the data structure.

	- `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.

	- `String get(String key, int timestamp)` Returns a value such that `set` was called previously, with `timestamp_prev <= timestamp`. If there are multiple such values, it returns the value associated with the largest `timestamp_prev`. If there are no values, it returns `""`.

 

**Example 1:**

```
Input
["TimeMap", "set", "get", "get", "set", "get", "get"]
[[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
Output
[null, null, "bar", "bar", null, "bar2", "bar2"]

Explanation
TimeMap timeMap = new TimeMap();
timeMap.set("foo", "bar", 1);  // store the key "foo" and value "bar" along with timestamp = 1.
timeMap.get("foo", 1);         // return "bar"
timeMap.get("foo", 3);         // return "bar", since there is no value corresponding to foo at timestamp 3 and timestamp 2, then the only value is at timestamp 1 is "bar".
timeMap.set("foo", "bar2", 4); // store the key "foo" and value "bar2" along with timestamp = 4.
timeMap.get("foo", 4);         // return "bar2"
timeMap.get("foo", 5);         // return "bar2"
```

 

**Constraints:**

	- `1 <= key.length, value.length <= 100`

	- `key` and `value` consist of lowercase English letters and digits.

	- `1 <= timestamp <= 10^7`

	- All the timestamps `timestamp` of `set` are strictly increasing.

	- At most `2 * 10^5` calls will be made to `set` and `get`.

---

## Brute Force

Store all (timestamp,value) pairs per key and on get linearly scan to find the largest timestamp ≤ given one, O(n) per query where n is number of entries for that key.

## Intuition

Because timestamps for each key are inserted in strictly increasing order, the list of timestamps is naturally sorted. **Binary search** can therefore locate the greatest timestamp not exceeding the query in logarithmic time.

## Optimal Approach

Maintain a **hash map** from key to a list of (timestamp, value) pairs kept in insertion order. For retrieval, perform a **binary search** on the timestamps list to find the rightmost timestamp ≤ target.

## Step-by-Step Algorithm

1. Initialize an empty dict mapping each key to two parallel lists: timestamps and values.
2. On set(key,value,t): append t to the timestamps list and value to the values list for that key.
3. On get(key,t): if key not present return ""; otherwise binary‑search the timestamps list for the rightmost index i with timestamps[i] ≤ t.
4. If such index exists return values[i]; else return "".

## Dry Run

- timeMap.set('foo','bar',1) → {'foo': timestamps=[1], values=['bar']}
- timeMap.get('foo',3): binary search finds index 0 (timestamp 1) → return 'bar'
- timeMap.set('foo','bar2',4) → timestamps=[1,4], values=['bar','bar2']
- timeMap.get('foo',5): binary search finds index 1 (timestamp 4) → return 'bar2'

---

## Code

```python
class TimeMap:
    def __init__(self):
        # key -> {'ts': [timestamps], 'val': [values]}
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = {'ts': [], 'val': []}
        self.store[key]['ts'].append(timestamp)
        self.store[key]['val'].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        ts_list = self.store[key]['ts']
        vals = self.store[key]['val']
        # binary search for rightmost ts <= timestamp
        lo, hi = 0, len(ts_list) - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if ts_list[mid] <= timestamp:
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return vals[ans] if ans != -1 else ""
```

## Complexity

| | Complexity | Why |
|---|---|---|
| **Time** | `O(log n) per get, O(1) per set` | Binary search on a sorted list of size n takes logarithmic time, while appending is constant. |
| **Space** | `O(m)` | We store each set operation once; m is total number of set calls (≤2·10^5). |

## Edge Cases

- Key never set → return empty string
- Query timestamp earlier than first stored timestamp → empty string
- Multiple sets with same timestamp never occur per constraints
- Large number of keys – dict handles them independently

---

## Interview Tips

- Mention that timestamps are strictly increasing, which guarantees the list stays sorted without extra work.
- Explain why binary search (bisect) is appropriate and discuss using Python's bisect module for clarity.
- State the time/space trade‑off: we trade a bit of extra memory for O(log n) queries, which meets the constraints.
- If asked, discuss how to handle deletions or out‑of‑order inserts (would need a balanced BST).

## Follow-up Questions

- How would you modify the design if timestamps could arrive out of order?
- Can you achieve O(1) get time using additional data structures?
- What if we needed to support range queries over timestamps?

## Key Takeaways

- When data is **monotonically ordered**, store it in a list and use **binary search** for fast look‑ups.
- A **hash map of lists** lets you isolate each key’s timeline, turning a 2‑D problem into many 1‑D problems.
- Python’s **bisect** module is a handy utility for implementing binary search on arrays.

## Related Problems

- 981. Time Based Key-Value Store
- 730. Count Different Palindromic Substrings (uses hashmap + binary search)
- 715. Range Module (interval handling)

---

> Draft generated with Groq (`openai/gpt-oss-120b`). Review before relying on it.
