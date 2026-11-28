"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

# input: lisst of interbvals
# output: integer, min num of rooms needed to scheduel without conflicts
# edge cases: same time (8,8), no intervls at all

# number of meeting rooms = start at 1. for every conflict, we add 1


# sort the intervals, every time we have a fonlcit, add to our counter. reutrn this at the end
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        active_rooms = 0
        max_rooms = 0
        sorted_start = sorted(interval.start for interval in intervals)
        sorted_end = sorted(interval.end for interval in intervals)
        s = 0
        e = 0
        while s < len(intervals):
            if sorted_start[s] < sorted_end[e]:
                active_rooms += 1
                s += 1
            else:
                active_rooms -= 1
                e += 1
            max_rooms = max(max_rooms, active_rooms)
        return max_rooms
        
        