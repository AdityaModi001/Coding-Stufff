# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        def node(Node):
            if Node is None:
                return 
            node(Node.left)
            node(Node.right)
            res.append(Node.val)
        
        node(root)
        return res
        