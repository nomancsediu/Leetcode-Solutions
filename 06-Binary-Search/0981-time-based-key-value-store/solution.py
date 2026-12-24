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
