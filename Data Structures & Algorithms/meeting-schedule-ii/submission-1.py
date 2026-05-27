"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        starts = []
        ends = []

        for interval in intervals:
            starts.append(interval.start)
            ends.append(interval.end)

        starts.sort()
        ends.sort()

        rooms = 0
        endPtr = 0

        for i in range(len(starts)):

            # overlap -> need new room
            if starts[i] < ends[endPtr]:
                rooms += 1

            # no overlap -> reuse room
            else:
                endPtr += 1

        return rooms