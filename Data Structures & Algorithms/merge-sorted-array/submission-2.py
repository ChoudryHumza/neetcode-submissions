class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        rightM = m - 1
        rightN = n - 1
        last = m+n - 1

        while rightN >= 0:
            if rightM >= 0 and nums1[rightM] > nums2[rightN]:
                nums1[last] = nums1[rightM]
                rightM -= 1
                last -= 1
            else:
                nums1[last] = nums2[rightN]
                rightN -= 1
                last -= 1
           
            
        
        
        
        


