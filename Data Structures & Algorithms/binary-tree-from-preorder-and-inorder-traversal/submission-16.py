# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        self.preidx = 0
        def dfs(L, R):
            if L > R:
                return None
            
            
            num = preorder[self.preidx]
            node = TreeNode(num)
            indx = inorder.index(num)
            self.preidx+=1
            node.left = dfs(L, indx-1)
            node.right = dfs(indx+1, R)
            return node
        
        return dfs(0,len(preorder)-1)