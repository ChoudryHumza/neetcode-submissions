class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        freq = defaultdict(int)
        L = R = 0
        result = 0
        stringList = list(s)
        replacement = 0

        for i in range(len(s)):
            freq[s[R]] += 1
            windowSize = R - L + 1
            replacement = windowSize - max(freq.values())
            
            while replacement > k:
                freq[s[L]] -= 1
                L += 1
                windowSize = R - L + 1
                replacement = windowSize - max(freq.values())

            R+=1

            result = max(result, windowSize)

        return result
