class Solution:
    def myPow(self, x: float, n: int) -> float:
        if(x == 0):
            return 0
        if(n == 0):
            return 1
        
        neg = True if(n<0) else False
        n = abs(n)

        @lru_cache(None)
        def power(p):
            if(p == 1):
                return x

            if(p%2 != 0):
                return x*power(p-1)
            
            half = p//2 
            return power(half)*power(half)
        
        ans = power(n)
        if(neg):
            ans = 1.0 / ans
        
        return ans
