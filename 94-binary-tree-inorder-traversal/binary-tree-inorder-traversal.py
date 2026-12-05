# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right]
import sys
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        def dfdnode(Node):
            if not Node:
                return
            dfdnode(Node.left)
            res.append(Node.val)
            print(res)
            dfdnode(Node.right)
        
        dfdnode(root)
        return res