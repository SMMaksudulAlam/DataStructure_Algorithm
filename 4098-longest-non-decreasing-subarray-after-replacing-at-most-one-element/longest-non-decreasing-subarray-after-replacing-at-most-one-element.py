class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        dq = deque()
        left = 0
        replace = 1
        ans = 1
        for right, e in enumerate(nums):
            if(not dq):
                dq.append([e, right])
                continue
            
            if(dq[-1][0]<=e):
                dq.append([e, right])
            else:
                if(replace == 0):
                    while(dq and dq[0][0] == nums[dq[0][1]]):
                        dq.popleft()
                    if(nums[dq[0][1]] > dq[0][0]):
                        dq.popleft()
                    else:
                         dq[0][0] = nums[dq[0][1]]
                    replace += 1
                
                if(dq[-1][0]<=e):
                    dq.append([e, right])
                else:
                    if(len(dq)>=2):
                        if(dq[-2][0]<=e):
                            dq[-1][0] = e
                            dq.append([e, right])
                        else:
                            dq.append([dq[-1][0], right])
                    else:
                        mini = min(e, dq[-1][0])
                        dq[-1][0] = mini
                        dq.append([mini, right])
                    replace = 0

            ans = max(ans, len(dq))
        if (replace == 1 and dq[0][1]>0):
            ans = max(ans, len(dq)+1)
        return ans

        #TC --> O(n)