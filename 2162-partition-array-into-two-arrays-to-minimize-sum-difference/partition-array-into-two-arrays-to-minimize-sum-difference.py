class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        """
        s = sum(nums)
        n_n = len(nums)
        n = n_n//2
        ans = math.inf
        @lru_cache(None)
        def part(ind, count, sm):
            nonlocal ans
            if(count == n):
                part1 = sm
                part2 = s - part1
                ans = min(ans, abs(part1-part2))
                return
            if(ind<0):
                return
            take = part(ind-1, count+1, sm+nums[ind])
            not_take = part(ind-1, count, sm)
            return

        part(n_n-1, 0, 0)
        return ans
        #TC --> n*n*sum
        """
        """
        maxi = -math.inf
        half = sum(nums) // 2
        n = len(nums) // 2

        def part(ind, cnt, sm):
            nonlocal maxi
            if(cnt == n):
                if(sm<=half):
                    maxi = max(maxi, sm)
                return 
            
            for i in range(ind, len(nums)):
                part(i+1, cnt+1, nums[i]+sm)
            return
        
        part(0, 0, 0)
        part1 = maxi
        part2 = sum(nums) - part1
        return abs(part1 - part2)

        #TC --> O((2n n)) --> O(2^(2n)) --> O(4^n) where 2n is the whole length of nums
        """

        mini_diff = math.inf
        sm = sum(nums)
        half = sm//2
        n = len(nums) // 2

        left = nums[:n]
        right = nums[n:]

        def calculate_comb_sum(arr, n):
            dic = {i: set() for i in range(n+1)}
            dic[0].add(0)

            for num in arr:
                for k in range(n, 0, -1):
                    k_minus_1_st = dic[k-1]
                    for e in k_minus_1_st:
                        dic[k].add(e + num)
            return dic
        
        left_dic = calculate_comb_sum(left, n)
        right_dic = calculate_comb_sum(right, n)

        for k in right_dic.keys():
            val = right_dic[k]
            lst = list(val)
            lst.sort()
            right_dic[k] = lst
        
        for k in range(n+1):
            left_sums = left_dic[k]
            right_sums = right_dic[n-k]

            for e in left_sums:
                ind = bisect_left(right_sums, half-e) #i only searched e instead of half-e
                if(ind == len(right_sums)):
                    continue
                sum_ge_half = e + right_sums[ind] #took the com_sum equal or just above the half
                rem = sm - sum_ge_half
                diff = abs(sum_ge_half - rem)
                mini_diff = min(mini_diff, diff)
        return mini_diff

        #TC --> (2^n)