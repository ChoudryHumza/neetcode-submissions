class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        
        for i, j in enumerate(range(m, m+n)):
            nums1[j] = nums2[i]
        
        def merge2(nums1):
            if len(nums1) == 1:
                return nums1
            
            mid = (len(nums1) - 1) // 2
            left = merge2(nums1[:mid+1])
            right = merge2(nums1[mid + 1:])
            
            return sortIt(left, right)

        def sortIt(left, right):

            i = 0
            j = 0
            result = []
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                elif right[j] < left[i]:
                    result.append(right[j])
                    j += 1
            
            if i == len(left):
                result.extend(right[j:])
            elif j == len(right):
                result.extend(left[i:])
            
            return result
                
        nums1[:] = merge2(nums1)
        return nums1






