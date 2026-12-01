import heapq as hq
class Solution:
    def timeTaken(self, arrival: list[int], state: list[int]) -> list[int]:
        prev_state = 1
        t = 0
        ans = [-1]*len(arrival)

        ex = deque()
        en = deque()

        ind = 0
        while(True):
            if(ind>=len(arrival) and not en and not ex):
                break

            while(ind < len(arrival) and arrival[ind] <= t):
                if(state[ind] == 1):
                    ex.append(ind)
                else:
                    en.append(ind)
                ind += 1

            if(not ex and not en):
                prev_state = 1 #i missed this hell! prev_state tracks the state of previous seconds, so it resets if the door is idle for a second. but, it kept track of the previous passing state.
                pass
            
            else:
                if(ex and en):
                    if(prev_state == 1):
                        ind_ = ex.popleft()
                        ans[ind_] = t
                    else:
                        ind_ = en.popleft()
                        ans[ind_] = t

                elif(ex):
                    ind_ = ex.popleft()
                    ans[ind_] = t
                    prev_state = 1

                elif(en):
                    ind_ = en.popleft()
                    ans[ind_] = t
                    prev_state = 0
                else:
                    pass
            t+=1
        return ans

        #TC --> O(nlogn) in previous i used heap
        #TC --> O(n), i don't need a heap, can use deque as the arrival is already sorted