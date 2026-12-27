class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        L =0
        total = 0
        solution = float("inf")
        for R in range(len(nums)):
            total += nums[R]
            while total >= target:
                solution = min(solution, R-L+1)
                total -= nums[L]
                L += 1
        return 0 if solution == float("inf") else solution

