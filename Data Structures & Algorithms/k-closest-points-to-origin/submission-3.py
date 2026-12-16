class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heaped = []
        for i in range(len(points)):
            value = math.dist(points[i],[0,0])
            heaped.append((value, points[i]))
        
        heapq.heapify(heaped)
        sol = []
        while k > 0:
            val = heapq.heappop(heaped)[1]
            sol.append(val)
            k-=1
        return sol
