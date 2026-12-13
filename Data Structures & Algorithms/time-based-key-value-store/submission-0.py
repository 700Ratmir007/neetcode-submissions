class TimeMap:

    def __init__(self):
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.d:
            self.d[key].append((value, timestamp))
            return
        self.d[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        lo = 0
        hi = len(self.d[key])
        while lo < hi:
            mid = (lo + hi) // 2
            if self.d[key][mid][1] > timestamp:
                hi = mid
            else:
                lo = mid + 1
        if lo - 1 >= 0:
            return self.d[key][lo - 1][0]
        return ""
