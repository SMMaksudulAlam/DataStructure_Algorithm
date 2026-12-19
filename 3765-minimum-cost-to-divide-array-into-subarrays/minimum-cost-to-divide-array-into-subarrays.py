class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        """
        pre = []
        sm = 0
        for n in nums:
            sm += n
            pre.append(sm)
        
        @lru_cache(None)
        def build(index, i):
            if(index>=len(nums)):
                return 0
            
            cst = 0

            ans = math.inf
            for ind in range(index, len(nums)):
                sm = pre[ind]
                cst += cost[ind]

                ans_ = (sm + k*i)*cst + build(ind+1, i+1)
                ans = min(ans, ans_)
            return ans
        
        ans = build(0, 1)
        return ans

        #TC --> n*n*n
        """

        pre = []
        sm = 0
        for n in nums:
            sm += n
            pre.append(sm)

        suf_cst = deque()
        cst = 0
        for c in cost[::-1]:
            cst+=c
            suf_cst.appendleft(cst)
        
        @lru_cache(None)
        def build(index):
            if(index>=len(nums)):
                return 0
            
            cst = 0

            ans = math.inf
            for ind in range(index, len(nums)):
                sm = pre[ind]
                cst += cost[ind]

                ans_ = sm*cst + k*suf_cst[index] + build(ind+1)
                ans = min(ans, ans_)
            return ans
        
        ans = build(0)
        return ans

        #TC --> n*n