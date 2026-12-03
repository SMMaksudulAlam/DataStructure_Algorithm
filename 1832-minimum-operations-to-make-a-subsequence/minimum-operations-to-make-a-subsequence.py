class Solution:
    def minOperations(self, target: list[int], arr: list[int]) -> int:
        
        """
        @lru_cache(None)
        def lcs(ind1, ind2):
            if(ind1<0 or ind2<0):
                return 0
            ans = 0
            if(target[ind1] == arr[ind2]):
                ans = 1 + lcs(ind1-1, ind2-1)
            else:
                ans = lcs(ind1-1, ind2)
                ans = max(ans, lcs(ind1, ind2-1))
            return ans
        
        lcs_len = lcs(len(target)-1, len(arr)-1)

        ans = len(target) - lcs_len
        return ans

        #TC --> O(m*n) which will get TLE
        """

        #maybe we can use two segment-tree-based solution here: (a) value update, (b) max update

        length = 10**5
        sg_max = [0]*(4*length)
        sg_lazy = [0]*(4*length)

        def query_sg_max(r_ind, rl, rr, lft, rght, val):
            if(sg_lazy[r_ind] != 0):
                sg_max[r_ind] = max(sg_max[r_ind], sg_lazy[r_ind])
                if(rl != rr):
                    sg_lazy[2*r_ind + 1] = max(sg_lazy[r_ind], sg_lazy[2*r_ind + 1])
                    sg_lazy[2*r_ind + 2] = max(sg_lazy[r_ind], sg_lazy[2*r_ind + 2])
                sg_lazy[r_ind] = 0 #before i mistakenly updated sg_max[r_ind]
            
            if(rr < lft or rl > rght or lft > rght): # i wrote the condition/login in a incorrect way.
                return 0
            
            if(rl >= lft and rr <= rght):
                sg_max[r_ind] = max(sg_max[r_ind], val)
                if(rl != rr):
                    sg_lazy[2*r_ind + 1] = max(val, sg_lazy[2*r_ind + 1])
                    sg_lazy[2*r_ind + 2] = max(val, sg_lazy[2*r_ind + 2])
                return sg_max[r_ind]
            
            mid = (rl + rr) // 2
            l_res = query_sg_max(2*r_ind + 1, rl, mid, lft, rght, val)
            r_res = query_sg_max(2*r_ind + 2, mid+1, rr, lft, rght, val)
            sg_max[r_ind] = max(sg_max[2*r_ind+1], sg_max[2*r_ind+2])
            return max(l_res, r_res) # before i returned sg_max[r_ind]

        dic = {}
        for i, e in enumerate(target):
            dic[e] = i
        
        for e in arr:
            if(e in dic):
                ind = dic[e]
                maxi = query_sg_max(0, 0, length, 0, ind-1, 0)
                query_sg_max(0, 0, length, ind, len(target)-1, maxi+1)
                #print(e, maxi)
        
        maxi = query_sg_max(0, 0, length, 0, len(target)-1, 0)
        return len(target) - maxi