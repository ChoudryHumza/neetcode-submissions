# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        self.total = 0
        def backtracking(node):
            if not node:
                return False
            self.total += node.val

            if not node.left and not node.right:
                if self.total == targetSum:
                    return True
                else:
                    self.total -= node.val
                    return False
            if backtracking(node.left):
                return True
            if backtracking(node.right):
                return True
            self.total -= node.val
            return False
        return backtracking(root)