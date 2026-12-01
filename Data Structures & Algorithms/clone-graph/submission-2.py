"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

# input: adj list node
# output: adh list node
# edge cases: empty node no nbeighbnore, return []
# one no neighhbors, reutrn [[]]

# oldtonew {old: new}
# if node in oldtonew: return oldtonew[node]
# run a dfs on the node
# if we already have the node in our. mpa, just reutrn it
# otherwise, create a copy and put it into the mpa
# then run the dfs on all its neighbors so we creayte a copy of all its neighbors
# return dfs(node) at the end 


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldtonew = {} # old: new
        def dfs(node):
            if node in oldtonew: return oldtonew[node]
            copy = Node(node.val)
            oldtonew[node] = copy
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            return copy
        return dfs(node) if node else None
        
        