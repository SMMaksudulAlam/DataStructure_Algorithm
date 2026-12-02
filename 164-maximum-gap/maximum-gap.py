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
        # i tried traditional bucket sort with size 10000 in the last successful submission, but it ultimately ended up with O(nlogn) time complexity. 

        # the following one explotis a nice way to fixing the size of each bucket, in the best case, the bucket size is the answer.

        maxi = max(nums)
        mini = min(nums)
        total_gap = maxi-mini
        if(total_gap == 0):
            return 0
        bucket_size = max(1, (total_gap)//(len(nums)))
        bucket_count = total_gap //(bucket_size) + 1
        buckets = [[] for _ in range(bucket_count)]

        for n in nums:
            b_ind = (n - mini) // bucket_size
            buckets[b_ind].append(n)
        
        ans = 0
        prev_maxi = None
        for ind, bckt in enumerate(buckets):
            if(bckt):
                if(prev_maxi == None):
                    prev_maxi = max(bckt)
                else:
                    cur_mini = min(bckt)
                    ans = max(ans, cur_mini - prev_maxi)
                    prev_maxi = max(bckt)
        return ans