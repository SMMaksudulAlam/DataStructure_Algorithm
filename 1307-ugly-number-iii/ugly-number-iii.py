class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        """
        a_sm = 0
        b_sm = 0
        c_sm = 0

        ans = None

        while(n>0):
            ans = min(a_sm+a, b_sm+b, c_sm+c)
            if(ans == a_sm+a):
                a_sm += a
            
            if(ans == b_sm+b):
                b_sm += b
            
            if(ans == c_sm+c):
                c_sm += c

            n-=1 

        return ans
        """
        a_b_c = [a, b, c]
        a_b_c.sort()
        a, b, c = a_b_c

        lcm_a_b = math.lcm(a, b)
        lcm_a_c = math.lcm(a, c)
        lcm_b_c = math.lcm(b, c)
        lcm_a_b_c = math.lcm(a, b, c)

        def count_n(num):
            ans = (num // a)
            ans += (num // b)
            ans -= (num // lcm_a_b)
            ans += (num // c)
            ans -= (num // lcm_a_c)
            ans -= (num // lcm_b_c)
            ans += (num // lcm_a_b_c)
            return ans
            
        
        left = 1
        right = 2*10**9
        ans = None
        while(left<=right):
            mid = (left + right)//2
            if(count_n(mid)>=n):
                ans = mid
                right = mid-1
            else:
                left = mid + 1
        return ans