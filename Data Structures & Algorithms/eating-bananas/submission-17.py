class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        ans = []
        length = len(piles)
        while l <= r:
            m = (l+r) // 2
            hours = h
            for i in range(length):
                remaining = math.ceil(piles[i] / m)
                hours -= remaining
                if hours < 0:
                    l = m + 1
                    break
            if hours >= 0:
                r = m - 1
                ans.append(m)
        return min(ans)
