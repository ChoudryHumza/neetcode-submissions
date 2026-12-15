# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        

        if not root:
            return []
        else:

            queue = deque()
            queue.append(root)
            solution = []
            while len(queue) > 0:
                for i in range(len(queue)):
                    cur = queue.popleft()
                    if i == 0:
                        solution.append(cur.val)
                    if cur.right:
                        queue.append(cur.right)
                    if cur.left:
                        queue.append(cur.left)
            return solution


