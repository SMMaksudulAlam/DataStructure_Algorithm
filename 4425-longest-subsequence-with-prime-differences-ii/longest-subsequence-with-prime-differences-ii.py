class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        limit = max(nums) - min(nums) + 1
        primes = [True]*(limit)
        primes[0] = False
        if(limit > 1):
            primes[1] = False

        i = 2

        while(i*i<=limit):
            if(primes[i]==True):
                ind = i + i
                while(ind < limit):
                    primes[ind] = False
                    ind += i
            i+=1

        cnt = []
        for i in range(len(nums)):
            ar = [1]*(len(nums))
            cnt.append(ar)

        ans = 1
        for i in range(1, len(nums)):
            n = nums[i]
            for j in range(i):
                pr_n = nums[j]
                cnt[i][j] = cnt[i-1][j]
                d = abs(n-pr_n)
                if(primes[d]):
                    cnt[i][i] = max(cnt[i][i], cnt[i][j]+1)
                ans = max(ans, cnt[i][i])
        
        return ans   