class TimeMap:

    def __init__(self):
        self.timeMap = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timeMap:
            self.timeMap[key] = []
            self.timeMap[key].append([timestamp, value])
        else:
            self.timeMap[key].append([timestamp, value])
        

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        if key not in self.timeMap:
            return res

        l, r = 0, len(self.timeMap[key]) - 1
        while l <= r:
            m = (l + r) // 2

            if self.timeMap[key][m][0] == timestamp:
                return self.timeMap[key][m][1]

            if self.timeMap[key][m][0] < timestamp:
                res = self.timeMap[key][m][1]
                l = m + 1
            else:
                r = m - 1
                res = (self.timeMap[key][r][1] if self.timeMap[key][r][0] < timestamp else "")

        return res