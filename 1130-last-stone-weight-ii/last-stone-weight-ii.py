class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        """
        ans = math.inf

        def iterate(stones):
            nonlocal ans
            if(len(stones) == 1):
                ans = min(ans, stones[0])
                return
            for i in range(len(stones)):
                for j in range(i+1, len(stones)):
                    stones_ = []
                    diff = abs(stones[i]-stones[j])
                    for k in range(len(stones)):
                        if(k == i or k == j):
                            continue
                        stones_.append(stones[k])
                    stones_.append(diff)
                    iterate(stones_)
        iterate(stones)
        return ans

        #TC --> O(n^4) X I did not consider the loops inside the follow-up recursive calls
        # it should be way more higher: O(n!*(n-1)!) or something similar

        """

        @lru_cache(None)
        def build(rem, ind):
            if(rem == 0):
                return True
            if(ind<0):
                return False
            
            if(rem >= stones[ind]):
                ans = build(rem-stones[ind], ind-1)
                if(ans):
                    return True
            ans = build(rem, ind-1)
            return ans
        
        sm = sum(stones)
        half = sm // 2
        ln = len(stones)
        for rem in range(half, -1, -1):
            if(build(rem, ln-1)):
                return sm - 2*rem
        return -1
        
        #TC --> O(n*sum(stones))