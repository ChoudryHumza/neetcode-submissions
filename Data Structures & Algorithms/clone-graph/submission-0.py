"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        visited = {}

        def dfs(vertex):
            if vertex is None:
                return None
            if vertex in visited:
                return visited[vertex]
            
            
            copy = Node(vertex.val)
            visited[vertex] = copy
            for obj in vertex.neighbors:
                copy.neighbors.append(dfs(obj))
            
            return copy
        
        return dfs(node)