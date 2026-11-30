class Solution:
    def climbStairs(self, n: int) -> int:
        
        if n > 1: 
            arr = [0] * (n + 1)
            arr[-1] = 1
            arr[-2] = 1
            for i in range(len(arr)-3, -1, -1):
                arr[i] = arr[i+1] + arr[i+2]

            return arr[0]
        else:
            return 1