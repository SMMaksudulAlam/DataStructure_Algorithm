class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if(len(nums)<2):
            return 0
        """
        mod = 10**5 + 1
        max_num = max(nums)
        max_len = min(max_num, 10**5) + 1
        track = [0]*(max_len)

        #0 = None
        #1 means <= 10**5
        #2 means > 10**5

        max_ind_1 = -math.inf
        min_ind_2 = math.inf
        nums = set(nums)

        for e in nums:
            if(e>=mod):
                ind = (e % mod)
                track[ind] += 2
                min_ind_2 = min(min_ind_2, ind)
            else:
                track[e] += 1
                max_ind_1 = max(max_ind_1, e)
        
        ind_1 = None
        ind_2 = None
        ans = 0

        for i in range(len(track)):
            if(track[i] == 1):
                if(ind_1 != None):
                    ans = max(ans, i - ind_1)
                ind_1 = i
            if(track[i] == 2):
                if(ind_2 != None):
                    ans = max(ans, i - ind_2)
                ind_2 = i
            elif(track[i] == 3):
                if(ind_1 != None):
                    ans = max(ans, i - ind_1)
                if(ind_2 != None):
                    ans = max(ans, i - ind_2)
                ind_1 = i
                ind_2 = i
        
        if(0<=max_ind_1<len(track) and 0<=min_ind_2<len(track)):
            diff = len(track) - max_ind_1
            diff += min_ind_2
            ans = max(ans, diff)
        return ans
        """
        # the above can handle 2*10**5 range only
        # can we use bucket sorting approach?

        bucket_size = 10000
        bucket_count = (max(nums))//bucket_size + 1
        buckets = [[] for _ in range(bucket_count)]

        nums = set(nums)
        for n in nums:
            b_ind = n // bucket_size
            buckets[b_ind].append(n)
        
        ans = 0
        filled_bucket_indx = []

        for ind, bckt in enumerate(buckets):
            if(bckt):
                filled_bucket_indx.append(ind)
            bckt.sort()
            for i in range(1, len(bckt)):
                ans = max(ans, bckt[i] - bckt[i-1])
        
        for i in range(1, len(filled_bucket_indx)):
            ans = max(ans, buckets[filled_bucket_indx[i]][0] - buckets[filled_bucket_indx[i-1]][-1])
        
        return ans 