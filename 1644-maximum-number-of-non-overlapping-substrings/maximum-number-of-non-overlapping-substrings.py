import heapq as hq
class Solution:
    def maxNumOfSubstrings(self, s: str) -> list[str]:
        ranges = {}
        for i, e in enumerate(s):
            if(e not in ranges):
                ranges[e] = [i, i]
            else:
                ranges[e][1] = i

        h = []

        for k, v in ranges.items():
            e = k
            start, end = v
            done = True

            ind = start
            while(ind < end):
                internal_e = s[ind]
                internal_start, internal_end = ranges[internal_e]
                if(internal_start < start):
                    done = False
                    break
                end = max(end, internal_end)
                ind += 1
            if(done):
                hq.heappush(h, (end-start+1, start, end))

        
        track = [0]*len(s)

        ans = []
        while(h):
            dis, start, end = hq.heappop(h)
            done = True
            for ind in range(start, end):
                if(track[ind] != 0):
                    done = False
                    break
            
            if(done):
                ans.append(s[start:end+1])

            for ind in range(start, end+1):
                track[ind] = 1

        return ans