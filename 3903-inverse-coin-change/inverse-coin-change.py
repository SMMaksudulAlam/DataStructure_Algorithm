class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        nums = []
        @lru_cache(None)
        def num_way(ind, rem):
            if(rem == 0):
                return 1
            if(ind < 0):
                return 0
            
            ans = 0
            if(rem >= nums[ind]):
                ans = num_way(ind, rem-nums[ind])
            ans += num_way(ind-1, rem)
            return ans
        
        for i in range(len(numWays)):
            if(numWays[i] == 1 and len(nums)==0):
                nums.append(i+1)
                continue

            numWay = num_way(len(nums)-1, i+1)
            if(numWay+1 == numWays[i]):
                nums.append(i+1)
            elif(numWay == numWays[i]):
                continue
            else:
                return []
        
        return nums

        #TC --> O(n**3)