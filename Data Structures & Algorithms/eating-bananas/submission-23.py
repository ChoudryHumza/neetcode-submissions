class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l = 1
        r = max(piles)
        length = len(piles)
        while l <= r:
            m = (l+r) // 2
            hours = h
            for i in range(length):
                hours -= math.ceil(piles[i] / m)
            if hours >= 0:
                r = m - 1
            elif hours < 0:
                l = m + 1
        return l
            

            

