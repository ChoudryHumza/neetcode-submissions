class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        arr = [0] * 2 * len(nums)
        k = len(nums)
        for i in range(len(nums)):
            arr[i] = nums[i]
            arr[k] = nums[i]
            k += 1
        return arr