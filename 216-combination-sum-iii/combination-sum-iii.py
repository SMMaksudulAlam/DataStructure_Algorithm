import heapq as hq
class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        nums = [i for i in range(1, 10)]
        
        def combine3(ind, cnt, rem):
            if(cnt<=0 or rem<=0 or ind<0):
                if(cnt == 0 and rem == 0):
                    return [[]]
                return None

            fin_ans = []
            if(rem-nums[ind]>=0):
                ans = combine3(ind-1, cnt-1, rem-nums[ind])
                if(ans != None):
                    for e in ans:
                        a = e[:] + [nums[ind]]
                        fin_ans.append(a)

            ans = combine3(ind-1, cnt, rem)
            if(ans != None):
                for e in ans:
                    a = e[:]
                    fin_ans.append(a)
            
            if(len(fin_ans)!=0):
                return fin_ans

            return None
        
        ans = combine3(len(nums)-1, k, n)
        return ans if ans != None else []

        #TC --> (k*9Ck)