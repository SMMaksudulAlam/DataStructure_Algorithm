class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        def check_sortable(ind, size):
            count = 0
            stack = []
            permit = True
            #maxi = nums[ind]
            #mini = nums[ind]
            maxi = math.inf
            for i in range(ind, ind+size):
                e = nums[i]
                #maxi = max(maxi, e)
                #mini = min(mini, e)
                if(not stack):
                    stack.append(e)
                else:
                    if(stack[-1]<=e and e<=maxi): # i missed e<=maxi part
                        stack.append(e)
                    else:
                        if(permit):
                            count = len(stack)
                            maxi = stack[0] #i forget this part
                            permit = False
                            if(e<=maxi): #i forget this part
                                stack = [e]
                        else:
                            return False
           #print(ind, size, stack, count)
            if(count + len(stack) == size):
                return True
            return False
        
        i = 1
        ans = 0
        n = len(nums)
        while(i <= n):
            if(n % i == 0):
                sortable = True
                prev_maxi = -math.inf #i declared this variable outside of the while
                for ind in range(0, n, i):
                    cur_mini = min(nums[ind:ind+i])
                    if(cur_mini < prev_maxi):
                        sortable = False
                        break
                    if(check_sortable(ind, i)):
                        prev_maxi = max(nums[ind:ind+i])
                    else:
                        sortable = False
                        break
                if(sortable):
                    ans += i
            i+=1
        return ans
