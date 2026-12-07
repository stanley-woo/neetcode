class SummaryRanges:
    def __init__(self):
        self.seen = set()
        self.start_end = {}
        self.end_start = {}

    def addNum(self, value: int) -> None:
        if value in self.seen:
            return
        
        self.seen.add(value)

        if value - 1 in self.end_start:
            new_start = self.end_start.pop(value - 1)
        else:
            # If there's no value - 1 then it is the start of its own new
            # Interval
            new_start = value
        
        if value + 1 in self.start_end:
            new_end = self.start_end.pop(value + 1)
        else:
            # If there's no value + 1 then it is the end of its own new
            # Interval
            new_end = value
        
        self.start_end[new_start] = new_end
        self.end_start[new_end] = new_start

    def getIntervals(self) -> List[List[int]]:
        sort = sorted(self.start_end.items())

        ans = []

        for s, e in sort:
            ans.append([s, e])
        
        return ans