# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:


        def dfs(node,minVal,maxVal)->bool:
            if node is None:
                return True
            if node.val <= minVal or node.val >= maxVal:
                return False
            if not dfs(node.left,minVal,node.val):
                return False
            if not dfs(node.right,node.val,maxVal):
                return False
            return True
        return dfs(root.left,-1000000000,root.val) and dfs(root.right,root.val,1000000000)
        