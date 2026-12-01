class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        dic = {}
        for i, e in enumerate(list1):
            dic[e] = i
        
        least_ind_sum = math.inf

        for i, e in enumerate(list2):
            if(e in dic):
                least_ind_sum = min(least_ind_sum, i + dic[e])
        
        ans = []
        for i, e in enumerate(list2):
            if(e in dic and i + dic[e] == least_ind_sum):
                ans.append(e)
                
        return ans
                