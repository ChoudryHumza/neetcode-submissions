class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        last = m + n - 1
        nums1P = m - 1
        nums2P = n - 1
        while nums2P >= 0:
            if nums1P >= 0 and nums1[nums1P] > nums2[nums2P]:
                nums1[last] = nums1[nums1P]
                last -=1
                nums1P -=1
            else:
                nums1[last] = nums2[nums2P]
                nums2P -=1
                last -=1
        
