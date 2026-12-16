class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sol = []

        def dfsBacktracking(i, cur, total):
            if total == target:
                sol.append(cur.copy())
                return
            if i == len(nums) or total > target:
                return
            
            cur.append(nums[i])
            dfsBacktracking(i, cur, total + nums[i])
            cur.pop()
            dfsBacktracking(i+1, cur, total)

        dfsBacktracking(0,[],0)
        return sol

