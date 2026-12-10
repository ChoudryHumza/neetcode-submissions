class Solution:
    def climbStairs(self, n: int) -> int:


        if n > 2:
                        
            prev = 1
            nextt = 1
            store = 0
            for i in range(n - 1):
                store = prev + nextt
                temp = prev
                prev = store 
                nextt = temp
                print(store)
        elif n == 1:
            return 1
        elif n == 2:
            return 2 

        return store
            
            
