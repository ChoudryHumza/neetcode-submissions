# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        

        def dfs(node):
            if not node:
                return None

            if key < node.val:
                node.left = dfs(node.left)
            elif key > node.val:
                node.right = dfs(node.right)
            elif key == node.val:
                if not node.right and not node.left:
                    return None
                elif not node.right:
                    return node.left
                elif not node.left:
                    return node.right
                elif node.left and node.right:
                    cur = node.right
                    while cur.left:
                        cur = cur.left
                    
                    temp = cur.val
                    self.deleteNode(node, cur.val)
                    node.val = temp
            return node
        
        return dfs(root)

            

