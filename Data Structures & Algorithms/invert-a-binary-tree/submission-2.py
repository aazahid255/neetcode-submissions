# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# input: roto of a binary tree
# output: root of a inverted binarty tree
# edge cases: empty tree -> None, one node return itself

# temp variable
# left_root = root.left
# root.left = root.right
# root.right = left_root
# invertTree(root.left)
# invertTree(root.right)

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        left_root = root.left
        root.left = root.right
        root.right = left_root
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root
        