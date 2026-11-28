class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        intervals.append(newInterval)
        intervals.sort()
        start = intervals[0][0]
        end = intervals[0][1]
        arr = []
        for i in range(1,len(intervals)):
            if end>=intervals[i][0]:
                end=max(end,intervals[i][1])
            else:
                arr.append([start,end])
                start = intervals[i][0]
                end = intervals[i][1]
        arr.append([start,end])
        return arr