
class TimeMap:

    def __init__(self):
        self.lookup = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.lookup[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        value = self.lookup[key]
        if value:
            return self.search(value, timestamp)
        return ""
    def search(self, values, target):
        low, right = 0, len(values)
        while low < right:
            mid = (low+right)//2
            if values[mid][0] > target:
                right = mid
            else:
                low = mid + 1
        if values[low-1][0] > target:
            return ""
        return values[low-1][1]
