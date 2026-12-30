# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node,maxValue)->int:
            if node is None:
                return 0

            count=0
            if maxValue<=node.val:
                maxValue=node.val
                count=1
            count += dfs(node.left,maxValue)
            count += dfs(node.right,maxValue)

            return count
        
        return dfs(root,root.val)
