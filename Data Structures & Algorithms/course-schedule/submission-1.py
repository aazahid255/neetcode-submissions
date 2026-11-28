# input: integer num courses, and prerequisites, which is the adj list of prerequisits you have to take
# output: boolena, true or false if it is possible
# edge cases: num courses 0, no prerequistis at all, cycle

# detect a cycle
# we need to go all the way down a prereq graph until we are an empty list
# if we ever encounter the same course twice, it is a cycle, and we return false
# initialize a premap
# iterate through prerequities
# add all its prereqws to its mpa
# we only retuen true once we reach an empty list as a base case (we are doing a dfs)
# if we ever have the same value appear again, we reutnr false?

# build adj list, then do a dfs from each vertex. in the dfs, we wanna check if we have visited this edge before or not, if we have we return false. then we check if thise course hsa no prereqs, so we return true. then we need to add it to a visitset, and run a dfs on all its prerqws. if any of these return false, we return falsse. othereise, we remove the prereq from the visitset, and set the prereq list to empty. then we run a loop on all edges, returning false if any return false. after loop ends, return true



class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = defaultdict(list)
        # build adj list
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        visitSet = set()
        def dfs(crs):
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True
            visitSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
            visitSet.remove(crs)
            preMap[crs] = []
            return True
        for i in range(numCourses):
            if not dfs(i): return False
        return True

         