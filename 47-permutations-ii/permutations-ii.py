class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        used =[False]*len(nums)
        ans = []

        hashes = set()

        def build(arr):
            if(len(arr) == len(nums)):
                strng = ""
                for e in arr:
                    strng += str(e)
                if(strng not in hashes):
                    ans.append(arr[:])
                    hashes.add(strng)
                    
            s = set()
            for i in range(len(nums)):
                if(used[i] == False and nums[i] not in s):
                    used[i] = True
                    build(arr+[nums[i]])
                    s.add(nums[i])
                    used[i] = False
            return
        
        build([])
        return ans