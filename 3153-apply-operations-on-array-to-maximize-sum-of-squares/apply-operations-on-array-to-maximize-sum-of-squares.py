class Solution:
    def maxSum(self, nums: List[int], k: int) -> int:
        """
        mod = 10**9 + 7
        nums.sort()
        dic = {}
        for i in range(len(nums)-k-1, -1, -1):
            e = nums[i]
            for b in range(32):
                if(e & (1<<b) != 0):
                    dic[b] = dic.get(b, 0) + 1
 
        for i in range(len(nums)-1, len(nums)-1-k, -1):
            e = nums[i]
            for b in range(32):
                if(e & (1<<b) == 0 and dic.get(b, 0)>0):
                    e |= (1 << b)
                    dic[b] -= 1
            nums[i] = e #i forgot this one
        
        ans = 0
        for i in range(len(nums)-1, len(nums)-1-k, -1):
            e = nums[i]
            ans = (ans + e*e) % mod

        return ans
        """
        # the previous one does not work, i did not count the bits of of top k in the first loop, as a result, those could not be shifted to the higher num
        
        # the following appraoch is, count all the bit of all the numbers, keep building the highest number with the available bit and summing their square up

        mod = 10**9 + 7
        dic = {}
        for i in range(len(nums)):
            e = nums[i]
            for b in range(32):
                if(e & (1<<b) != 0):
                    dic[b] = dic.get(b, 0) + 1

        ans = 0
        for i in range(k):
            e = 0
            for b in range(32):
                if(dic.get(b, 0)>0):
                    e |= (1 << b)
                    dic[b] -= 1
            ans = (ans + e*e)%mod
        return ans
