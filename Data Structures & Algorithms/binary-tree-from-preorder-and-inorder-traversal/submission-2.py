# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        inorderHash = {}
        for i, num in enumerate(inorder):
            inorderHash[num] = i
        
        index = 0
        def build(s, e):
            nonlocal index
            if s > e:
                return None

            root = TreeNode(preorder[index])
            index += 1
            mid = inorderHash[root.val]
            root.left = build(s, mid-1)
            root.right = build(mid+1, e)

            
            return root
        return build(0, len(preorder)-1)