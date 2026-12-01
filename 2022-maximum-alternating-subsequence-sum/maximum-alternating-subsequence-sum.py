class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        ar = [nums[0]]
        for e in nums[1:]:
            if((len(ar)-1)%2 == 0):
                if(e>=ar[-1]):
                    ar[-1] = e
                else:
                    ar.append(e)
            else:
                if(e<=ar[-1]):
                    ar[-1] = e
                else:
                    ar.append(e)
        
        even_sum = 0
        odd_sum = 0

        if(len(ar)%2==0):
            ar.pop()

        for i in range(len(ar)):
            if(i%2==0):
                even_sum += ar[i]
            else:
                odd_sum += ar[i]
                
        return even_sum - odd_sum