class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        

        l=0
        r=k
        total = 0
        count = 0
        for r in range(len(arr)):
            if r - l + 1 == k:
                total += arr[r]
                if total // k >= threshold:
                    count += 1
                total -= arr[l]
                l += 1
                continue
            total += arr[r]
        return count




