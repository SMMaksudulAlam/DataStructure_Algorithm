class Solution:
    def maximumScore(self, nums: list[int], k: int) -> int:
        next_mini = deque()
        prev_mini = deque()

        stack = deque()
        for i in range(len(nums)-1, -1, -1):
            e = nums[i]
            while(stack and stack[0][0]>=e):
                stack.popleft()
            
            if(not stack):
                next_mini.appendleft(len(nums))
            else:
                next_mini.appendleft(stack[0][1])
            
            stack.appendleft((e, i))
        
        stack = deque()
        for i in range(len(nums)):
            e = nums[i]
            while(stack and stack[-1][0]>=e):
                stack.pop()
            
            if(not stack):
                prev_mini.append(-1)
            else:
                prev_mini.append(stack[-1][1])
            
            stack.append((e, i))
        

        ans = nums[k]

        for i in range(len(nums)):
            prev_ind = prev_mini[i]
            next_ind = next_mini[i]

            if(not prev_ind < k < next_ind):
                continue
            
            val = (next_ind - prev_ind - 1)*nums[i]
            ans = max(ans, val)

        return ans

            
        


