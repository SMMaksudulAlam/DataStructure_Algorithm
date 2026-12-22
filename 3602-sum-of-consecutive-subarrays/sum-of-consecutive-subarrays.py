class Solution:
    def getSum(self, nums: List[int]) -> int:
        prev = 0
        ans = 0
        left = 0
        mod = 10**9+7
        for right in range(len(nums)):
            if(right==0):
                ans += nums[right]
                prev = nums[right]
            else:
                if(abs(nums[right]-nums[right-1]) == 1):
                    if(nums[right]-nums[right-1] == nums[left+1]-nums[left]):
                        ln = right-left+1
                        prev = (prev + (ln*nums[right])) % mod
                        ans = (ans + prev) % mod
                    else:
                        left = right-1
                        prev = nums[left]
                        ln = right-left+1
                        prev = (prev + (ln*nums[right])) % mod
                        ans = (ans + prev) % mod
                else:
                    prev = nums[right]
                    ans = (ans + prev) % mod
                    left = right
        return ans
                    

#1 = 1
#1,2 2 = 5
#1,2,3 2,3 3 = 14
