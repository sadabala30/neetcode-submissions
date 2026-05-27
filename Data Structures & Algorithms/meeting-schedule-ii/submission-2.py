"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Ask:What decision am I making every step?
        # Answer:Can I reuse a room?
        # Then ask:What info decides that?
        # Answer:Earliest room free time.
        # Then ask:How do I get smallest value fast repeatedly?
        # Answer:Min heap.
        minheap=[]
        n = len(intervals)
        max_rooms=0
        intervals.sort(key=lambda x: x.start)
        for i in range(n):
#If heap stores intervals, Python cannot heapify custom objects unless we define comparison (__lt__).
#so put only .end to the heap as we only need that for comparison
            while minheap:
                free_room = minheap[0]
                if intervals[i].start>=free_room:
                    heapq.heappop(minheap)
                else:
                    break
            heapq.heappush(minheap,intervals[i].end)
            max_rooms = max(max_rooms, len(minheap))                
                    
        return max_rooms


