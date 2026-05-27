"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        minheap = []
        rooms = 0
        intervals.sort(key=lambda i: i.start)
        
        for i in range(len(intervals)):
            # 2cases: 1) overlap 2) no overlap
            #1) if there is no overlap, remove all endtimes < curr starttime
            #2) in both overlap and no overlap cases, we push curr endtime into the heap 
            while minheap and minheap[0] <= intervals[i].start:  # (0,8),(8,10) is NOT considered a conflict at 8
                heapq.heappop(minheap)
            heapq.heappush(minheap, intervals[i].end)

            rooms = max(rooms, len(minheap))
        return rooms