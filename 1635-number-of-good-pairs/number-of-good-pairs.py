class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        dic = {}
        for e in nums:
            dic[e] = dic.get(e, 0) + 1
        
        ans = 0
        for k, v in dic.items():
            v-=1
            ans += (v*(v+1))//2
        return ans