class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        mod = 10**9 + 7

        length = len(nums)
        sqsum_seg_tree = [0]*(4*length)
        sm_seg_tree = [0]*(4*length)
        lazy_seg_tree = [0]*(4*length)

        last_ind = {}

        def range_query_update(root_ind, left, right, r_left, r_right, val):
            if(lazy_seg_tree[root_ind] != 0):
                ln = right - left + 1
                v = lazy_seg_tree[root_ind]

                sqsum_seg_tree[root_ind] += (2*sm_seg_tree[root_ind]*v + ln*v*v) 
                sm_seg_tree[root_ind] += (ln * lazy_seg_tree[root_ind])

                if(left != right):
                    lazy_seg_tree[2*root_ind+1] += lazy_seg_tree[root_ind]
                    lazy_seg_tree[2*root_ind+2] += lazy_seg_tree[root_ind]

                lazy_seg_tree[root_ind] = 0

            if(r_left > right or r_right < left or left>right):
                return
            
            if(left >= r_left and right <= r_right):
                ln = right - left + 1

                sqsum_seg_tree[root_ind] += (2*sm_seg_tree[root_ind]*val + ln*val*val)
                sm_seg_tree[root_ind] += (ln * val)

                if(left != right):
                    lazy_seg_tree[2*root_ind+1] += val
                    lazy_seg_tree[2*root_ind+2] += val
                return
            
            mid = (left + right) // 2
            range_query_update(2*root_ind+1, left, mid, r_left, r_right, val)
            range_query_update(2*root_ind+2, mid+1, right, r_left, r_right, val)

            sqsum_seg_tree[root_ind] = sqsum_seg_tree[2*root_ind+1] + sqsum_seg_tree[2*root_ind+2]
            sm_seg_tree[root_ind] = sm_seg_tree[2*root_ind+1] + sm_seg_tree[2*root_ind+2] 
            return

        ans = 0
        for i, e in enumerate(nums):
            if(e in last_ind):
                range_query_update(0, 0, len(nums)-1, last_ind[e]+1, i, 1)
            else:
                range_query_update(0, 0, len(nums)-1, 0, i, 1)
            last_ind[e] = i
            ans = (ans + sqsum_seg_tree[0]) % mod
        return ans