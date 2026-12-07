import sys
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def checkdepth(node):
            if node is None:
                return 0
            else:
                left_dept = checkdepth(node.left)
                right_depth = checkdepth(node.right)
                max_depth = max(left_dept,right_depth) +1
                return max_depth

        return checkdepth(root)
        


