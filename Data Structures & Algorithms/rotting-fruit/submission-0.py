class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        ROW = len(grid)
        COL = len(grid[0])
        visited = set()
        queue = deque()
        self.time = 0
        self.fresh = 0
        if not grid:
            return -1
        
        def bfs():
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            self.time = 0
            while queue and self.fresh > 0:
                length = len(queue)
                for i in range(length):
                    r, c = queue.popleft()
                    for dr, dc in directions:
                        nr = r + dr
                        nc = c + dc
                        if nr in range(ROW) and nc in range(COL) and (nr,nc) not in visited and grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            queue.append((nr,nc))
                            visited.add((nr,nc))
                            self.fresh -= 1
                self.time += 1



        for row in range(ROW):
            for col in range(COL):
                if grid[row][col] == 2 or grid[row][col] == 1 and (row,col) not in visited:
                    if grid[row][col] == 1:
                        self.fresh += 1
                    else:
                        queue.append((row, col))
                        visited.add((row,col))
        bfs()
        return self.time if self.fresh == 0 else -1
