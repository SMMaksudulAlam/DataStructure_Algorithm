import heapq as hq
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        h = []
        hq.heappush(h, (-a, 'a'))
        hq.heappush(h, (-b, 'b'))
        hq.heappush(h, (-c, 'c'))

        s = ""
        while(h):
            cnt, ch = hq.heappop(h)
            if(cnt == 0):
                continue
            cnt = -cnt
            if(len(s)>=2):
                if(s[-1]==ch and s[-2]==ch):
                    if(not h or h[0][0] == 0):
                        return s # i returned "" as i overlooked the description
                    cnt_, ch_ = hq.heappop(h)
                    cnt_ = -cnt_
                    s+=ch_
                    cnt_-=1 #i missed this decreament
                    hq.heappush(h, (-cnt_, ch_))
                    hq.heappush(h, (-cnt, ch))
                else:
                    s+=ch
                    cnt-=1
                    hq.heappush(h, (-cnt, ch))
            else:
                s+=ch
                cnt-=1
                hq.heappush(h, (-cnt, ch))
        return s

        #TC --> O(n)