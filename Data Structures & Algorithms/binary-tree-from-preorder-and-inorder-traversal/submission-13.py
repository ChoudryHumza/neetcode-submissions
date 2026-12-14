# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        mapped = defaultdict(int)
        for i, num in enumerate(inorder):
            mapped[num] = i
        self.preidx = 0

        def dfs(left, right):
            if left > right:
                return None

            inorderidx = mapped[preorder[self.preidx]]
            val = preorder[self.preidx]
            self.preidx += 1
            node = TreeNode(val)
            node.left = dfs(left, inorderidx-1)
            node.right = dfs(inorderidx+1, right)

            return node
        

        return dfs(0, len(inorder)-1)