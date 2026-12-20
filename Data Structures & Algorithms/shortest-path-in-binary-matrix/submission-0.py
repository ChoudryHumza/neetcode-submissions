class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        
        if not grid or grid[0][0] != 0 or grid[len(grid)-1][len(grid[0])-1] != 0:
            return -1
        self.queue = deque()
        self.visited = set([(0, 0)])
        self.rows, self.cols = len(grid), len(grid[0])

        def bfs(rn,cn, length):
            self.queue.append((rn,cn, length))
            directions = [[0,1], [0,-1], [1,0], [-1,0], [-1,1], [-1,-1], [1,-1], [1,1]]
            while self.queue:
                r, c, length = self.queue.popleft()
                if r == len(grid)-1 and c == len(grid[0])-1:
                    return length
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr in range(self.rows) and nc in range(self.cols) and (nr, nc) not in self.visited and grid[nr][nc] == 0:
                        self.visited.add((nr, nc))
                        self.queue.append((nr, nc, length+1))
            return -1

        
        return bfs(0,0,1)