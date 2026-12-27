class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:


        
        l = r = 0
        count = 1
        while r < len(nums):


            while r < len(nums)-1 and nums[r+1] == nums[r]:
                count += 1
                r+=1
            
            for i in range(min(2, count)):
                nums[l] = nums[r]
                l+=1
            r+=1
            count = 1
    
        return l
    

       
