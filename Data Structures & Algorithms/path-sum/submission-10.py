# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        def dfs(added, node):
            if not node:
                return False

            added += node.val
            if dfs(added, node.left):
                return True
            if dfs(added, node.right):
                return True
            
            if added == targetSum and node.left == None and node.right == None:
                return True
            added -= node.val
            return False

        return dfs(0, root)