# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        

        if not root:
            return None
        
        if root.val == key:
            if not root.left and not root.right:
                return None
            elif root.left and root.right:
                cur = root.right
                while cur.left:
                    cur = cur.left
                temp = cur.val
                root.right = self.deleteNode(root.right, cur.val)
                root.val = temp
            elif root.left:
                return root.left
            elif root.right:
                return root.right


        root.left = self.deleteNode(root.left, key)
        root.right = self.deleteNode(root.right,key)

        return root
