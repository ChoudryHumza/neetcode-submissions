class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        self.original = image[sr][sc]
        row, col = len(image), len(image[0])
        if self.original == color:
            return image
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= row or c >= col:
                return
            
            if image[r][c] != self.original:
                return
            else:
                image[r][c] = color
            
            dfs(r, c-1)
            dfs(r, c+1)
            dfs(r+1, c)
            dfs(r-1, c)
        
        dfs(sr, sc)
        return image
