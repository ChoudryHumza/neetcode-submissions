class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        one = 0
        two = len(numbers)-1

        while one < two:
            if numbers[one] + numbers[two] < target:
                one += 1
            elif numbers[one] + numbers[two] > target:
                two -= 1
            else:
                return [one+1, two+1]
        return -1