class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        ans = None
        for i, e in enumerate(nums):
            if(e == i):
                continue
            if(ans == None):
                ans = e
            else:
                ans &= e
        
        return ans if ans else 0