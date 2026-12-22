class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ans = []
        left = 0
        right = 1
        while(right<len(nums)):
            while(right<len(nums) and nums[right]==nums[right-1]+1):
                right += 1
            if(left + 1 == right):
                ans.append(str(nums[left]))
            else:
                ans.append(str(nums[left])+"->"+str(nums[right-1]))

            left = right
            right += 1
            
        if(left==len(nums)-1):
            ans.append(str(nums[left]))
        return ans