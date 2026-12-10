class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        l = 0
        row = len(matrix)
        col = len(matrix[0])
        r = row * col - 1

        while l <= r:
            m = (l+r) // 2
            ans =  matrix[m // col][m % col] 
            if ans < target:
                l = m + 1
            elif ans > target:
                r = m - 1
            elif ans == target:
                return True
        return False
