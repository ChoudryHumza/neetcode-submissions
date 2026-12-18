class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        mapped = {}
        for i, num in enumerate(nums):
            remaining = target - num
            if remaining in mapped and mapped.get(remaining) != i:
                return [mapped.get(remaining), i]
            mapped[num] = i
        return False