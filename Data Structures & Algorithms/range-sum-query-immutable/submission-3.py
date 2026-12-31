class NumArray:

    def __init__(self, nums: List[int]):
        self.arr = []
        self.nums = nums
        self.arr.append(nums[0])
        for i in range(1, len(nums)):
            self.arr.append(nums[i] + self.arr[-1])
        #print(self.arr)


    def sumRange(self, left: int, right: int) -> int:

        if 0 <= left and right < len(self.arr):
            if left == right:
                return self.nums[right]
            elif left == 0:
                return self.arr[right]
            else:
                sol = self.arr[right] - self.arr[left-1]
                return sol
        else:
            return 0
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)