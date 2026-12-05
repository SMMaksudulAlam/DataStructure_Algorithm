class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        """
        hold = -1
        sm = 0
        ans = -math.inf
        left = 0

        for right in range(len(arr)):
            e = arr[right]
            if(e>=0):
                sm += e
            else:
                if(hold != -1):
                    while(left <= hold):
                        sm -= arr[left]
                        left += 1
                    hold = -1
                sm += e
                hold = right

            if(hold >= 0 and left != right):
                ans = max(ans, sm-arr[hold])
            else:
                ans = max(ans, sm)

        return ans
        """
        #the previous one is a wrong concept. i planned to keep only a single -ve in side the window at most. but, the reality is that multiple -ve in the window to get the best result

        """
        mini = arr[0]
        sm = arr[0]
        ans = arr[0]

        for i in range(1, len(arr)):
            if(sm <= 0):
                if(sm - mini <= 0):
                    sm = arr[i]
                    mini = arr[i]
                    ans = max(ans, sm)
                else:
                    sm += arr[i]
                    mini = min(mini, arr[i])
                    ans = max(ans, sm-mini)
            else:
                sm += arr[i]
                mini = min(mini, arr[i])
                ans = max(ans, sm, sm-mini)
        return ans
        """
        #this shit also fails
        
        """
        one_del = -math.inf
        no_del = arr[0]
        ans = arr[0]

        for e in arr[1:]:
            one_del = max(no_del, one_del + e)
            no_del = max(e, no_del+e)
            ans = max(ans, one_del, no_del)
        return ans
        """

        no_del = -math.inf
        one_del = -math.inf
        ans = -math.inf

        for e in arr:
            one_del = max(one_del+e, no_del)
            no_del = max(no_del+e, e)
            ans = max(ans, no_del, one_del)
        return ans
        