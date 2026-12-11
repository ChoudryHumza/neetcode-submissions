class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        l = 0 
        count = 0       
        for i, num in enumerate(nums):
            if num != val:
                nums[l] = nums[i]
                l += 1
                count += 1
            elif num == val:
                continue
        
        return count
            
