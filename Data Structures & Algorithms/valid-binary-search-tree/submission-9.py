# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# input: root of bst
# output: booleanm, true or false if it is a bst
# edge cases: empty root, only one node in root

# inorder traversal, dfs
# if not root: return fasle
# decalre a global max before our dfs function
# create a dfs functon that takes in a node
# if node is empty, return true
# if not dfs(root.left): return False
# if root.val < max: return False invariant violated
# max = root.val
# return dfs(root.right)
# return dfs(root)

# 2
#1 3
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        max_num = float('-inf')
        def dfs(node):
            nonlocal max_num
            if not node: return True
            if not dfs(node.left): return False
            if node.val <= max_num: return False
            max_num = node.val
            return dfs(node.right)
        return dfs(root)
        