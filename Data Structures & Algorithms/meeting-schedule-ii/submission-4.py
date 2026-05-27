import heapq

class Room:
    def __init__(self, interval):
        self.end = interval.end

    # teach heap how to compare Room objects
    def __lt__(self, other):
        return self.end < other.end


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        minheap = []
        max_rooms = 0

        # sort by start time
        intervals.sort(key=lambda x: x.start)

        for interval in intervals:

            # remove all free rooms
            while minheap and interval.start >= minheap[0].end:
                heapq.heappop(minheap)

            # occupy room till current meeting ends
            heapq.heappush(minheap, Room(interval))

            # current rooms occupied
            max_rooms = max(max_rooms, len(minheap))

        return max_rooms