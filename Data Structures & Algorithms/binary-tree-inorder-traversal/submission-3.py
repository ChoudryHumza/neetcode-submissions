# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
sol = []
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
        sol = []
        if not root:
            return sol
        
        def traverse(root):
            if not root:
                return None
                
            traverse(root.left)
            sol.append(root.val)
            traverse(root.right)

        traverse(root)
        return sol
        