class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        ans = []
        for e in nums:
            if(e < 0):
                e = -e
            ind = e - 1
            if(nums[ind] < 0):
                ans.append(e)
            else:
                nums[ind] = -nums[ind]
        
        for i in range(len(nums)):
            if(nums[i]>0):
                ans.append(i+1)
        return ans