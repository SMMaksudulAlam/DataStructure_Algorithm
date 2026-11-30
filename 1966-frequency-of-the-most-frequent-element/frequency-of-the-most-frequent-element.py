import heapq as hq
class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans = 1
        left = 0
        
        for right in range(1, len(nums)):            
            k -= (nums[right]-nums[right-1])*(right-left)
            while(k<0):
                k+=(nums[right]-nums[left])
                left+=1
            ans = max(ans, right-left+1)

        return ans

        #TC --> O(nlogn)