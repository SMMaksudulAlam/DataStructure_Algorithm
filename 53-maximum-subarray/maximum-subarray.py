class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ans = -inf
        sm = 0
        for n in nums:
            sm = max(n, sm+n)
            ans = max(ans, sm)
        return ans