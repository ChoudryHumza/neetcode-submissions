class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        
        prefixArray = []
        prefixArray.append(nums[0])
        for i in range(1, len(nums)):
            prefixArray.append(nums[i]+prefixArray[-1])
        
        for i in range(len(nums)):
            if i == 0:
                if 0 == prefixArray[-1] - prefixArray[0]:
                    return i
            elif i == len(nums)-1:
                if prefixArray[i-1] == 0:
                    return i
            else:
                 if prefixArray[i-1] == prefixArray[-1] - prefixArray[i]:
                    return i
        return -1
        
            
