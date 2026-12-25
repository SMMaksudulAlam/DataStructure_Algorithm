class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        sm = sum(nums)
        rem = sm % p
        if(rem == 0):
            return 0
        
        prefix_sm = {0: -1}
        p_sm = 0
        ans = len(nums)
        for i, e in enumerate(nums):
            p_sm += e

            rem_rem = (p_sm - rem) % p
            if(rem_rem in prefix_sm):
                ans = min(ans, i - prefix_sm[rem_rem])
            
            prefix_sm[p_sm % p] = i
        
        return ans if ans != len(nums) else -1