class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        """
        ans = 0
        for i in range(len(nums)):
            s = set()
            for j in range(i, len(nums)):
                e = nums[j]
                s.add(e)
                if(len(s)==k):
                    ans += 1
                if(len(s)>k):
                    break
        return ans

        #TC --> O(n*n)
        """

        #solving the sub-array count with unique <=k

        less_eq = 0
        dic = {}
        left = 0
        for right in range(len(nums)):
            e = nums[right]
            dic[e] = dic.get(e, 0) + 1
            while(len(dic.keys())>k):
                prev_e = nums[left]
                dic[prev_e] -= 1
                if(dic[prev_e] == 0):
                    del dic[prev_e]
                left += 1
            less_eq += (right-left + 1)
        
        #solving the sub-array count with unique <k
        less = 0
        dic = {}
        left = 0
        for right in range(len(nums)):
            e = nums[right]
            dic[e] = dic.get(e, 0) + 1
            while(len(dic.keys())>=k):
                prev_e = nums[left]
                dic[prev_e] -= 1
                if(dic[prev_e] == 0):
                    del dic[prev_e]
                left += 1
            less += (right-left + 1)
        
        return less_eq - less