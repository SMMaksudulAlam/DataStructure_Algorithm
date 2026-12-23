class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        """
        first_buy = {i: 1 for i in range(len(items))}

        for i in range(len(items)):
            for j in range(len(items)):
                if(i==j):
                    continue
                if(items[j][0] % items[i][0] == 0):
                    first_buy[i] += 1
        
        @lru_cache(None)
        def buy(rem, ind, first):
            if(ind<0 or rem<=0):
                return 0
            ans = 0
            if(rem - items[ind][1]>=0):
                if(first == True):
                    ans = first_buy[ind] + buy(rem - items[ind][1], ind, False)
                else:
                    ans = 1 + buy(rem - items[ind][1], ind, False)
            ans = max(ans, buy(rem, ind-1, True))
            return ans
        
        ans = buy(budget, len(items)-1, True)
        return ans

        #TC -->O(min(budget * len(items), len(items)*len(items)))
        """

        #it is a tricky problem indeed. i used if(rem==0) return first_buy[ind]; it actually did not work out as it does not ensure the first buy.

        # so i modified as above with first parameters.
        # it works but gets MLE

        # now i convert this to tabular to get rid of MLE


        first_buy = {i: 1 for i in range(len(items))}

        for i in range(len(items)):
            for j in range(len(items)):
                if(i==j):
                    continue
                if(items[j][0] % items[i][0] == 0):
                    first_buy[i] += 1

        last_row = [0]*(budget+1)
        for i in range(len(items)):
            p = items[i][1]
            curr_row = [0]*(budget+1)
            for b in range(budget+1):
                curr_row[b] = last_row[b]
                take = 0
                if(b-p>=0):
                    take = first_buy[i] + last_row[b-p]  #this points are crucial
                    take = max(take, 1 + curr_row[b-p])  #this points are crucial
                curr_row[b] = max(curr_row[b], take)
            last_row = curr_row
        return last_row[-1]