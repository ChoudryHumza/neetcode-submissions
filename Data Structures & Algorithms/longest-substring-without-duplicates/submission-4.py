class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        tracker = set()
        L = 0
        maxDistance = 0
        for R in range(len(s)):
            
            if s[R] in tracker:
                while s[L] != s[R]:
                    tracker.discard(s[L])
                    L+= 1
                L+=1
            else:
                tracker.add(s[R])
            
            maxDistance = max(maxDistance, R - L+1)

        return maxDistance

