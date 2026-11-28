# input: num courses, prerequisite pairs
# output: order of courses we can take
# edge cases: num courseds = 0, no prereqs at all, cycle

# dfs on graphs, adj list

# intialize output array
# if a course has an empty list of prereqs, that can just go at the end
# we want to run dfs on crs, if there is a path, we want to add this path in order. maybe use a queue? bc then as we go thorugh the path, we can get to the end, and add it to our queue
# initialze a qeuue, and run the same bfs we usuallt do, keep a visit set, if we ever reach visit set again, we just return false and when we are ever running dfs at the end, if we return false, then we just reutrn []
# run a qeueu and once we get to an empty list, we append that course to the queue


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        visitSet = set()
        cycleSet = set()
        order = []
        def dfs(crs):
            if crs in cycleSet:
                return False
            if crs in visitSet:
                return True
            cycleSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
            order.append(crs)
            cycleSet.remove(crs)
            visitSet.add(crs)
            return True
        for crs in range(numCourses):
            if not dfs(crs): return []
        return order