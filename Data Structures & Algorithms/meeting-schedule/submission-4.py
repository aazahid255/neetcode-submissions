"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""


#input: list of tuples, intervals
#output: boolean true or false, if theres no conflucts
# edge cases: overlapping itnervals (0, 30) ( 5, 10), no intervals at all

# sorting the first part
# going through, and if interval[1] > interval[1]: return fasle
# return true

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda i: i.start)
        for i in range(len(intervals) - 1):
            if intervals[i].end > intervals[i + 1].start:
                return False
        return True
