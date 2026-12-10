class Solution:
    def climbStairs(self, n: int) -> int:
        
        prev = 0
        cur = 1

        for i in range(n):
            temp = prev
            prev = cur
            cur = temp + prev
        return cur