class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        dd_neg = False
        if(dividend < 0):
            dividend = -dividend
            dd_neg = True
        
        dr_neg = False
        if(divisor < 0):
            divisor = -divisor
            dr_neg = True
        
        if(dividend == 0 or divisor > dividend):
            return 0
        
        ar = [(divisor, 1)] #[(3, 1)]
        
        while(True):
            div, cnt = ar[-1]
            div += div
            cnt += cnt
            if(div > dividend):
                break
            ar.append((div, cnt))
        
        # [(3, 1), (6, 2)]
        
        def bin_search(num):
            left = 0
            right = len(ar)-1
            if(num > ar[-1][0]):
                return right + 1
            ans = right
            while(left <= right):
                mid = ((left + right) >> 1)
                if(ar[mid][0] <= num):
                    ans = mid
                    left = mid + 1
                else:
                    right = mid - 1
            return ans
        
        ans = 0
        while(dividend >= divisor): 
            ind = bin_search(dividend) #2 0
            if(ind == len(ar)):    
                ans += ar[-1][1] #2
                dividend -= ar[-1][0] #4
            else:
                dividend -= ar[ind][0] #1
                ans += ar[ind][1] #3
        
        if((dd_neg == True and dr_neg == False) or (dd_neg == False and dr_neg == True)):
            ans = -ans
        
        if(ans>2**31-1):
            ans = 2**31-1
        if(ans< -2**31):
            ans = -2**31
            
        return ans 