class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        
        rows = len(matrix)
        col = len(matrix[0])
        l = 0
        r = col - 1
        

        
        for i in range(rows):
            if matrix[i][l] <= target <= matrix[i][r]:
                while l <= r:
                    mid = (l+r) // 2
                    if target < matrix[i][mid]:
                        r = mid - 1
                    elif target > matrix[i][mid]:
                        l = mid + 1
                    elif target == matrix[i][mid]:
                        return True                
        return False 


