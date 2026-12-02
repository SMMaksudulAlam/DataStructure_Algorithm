class Solution:
    def splitPainting(self, segments: list[list[int]]) -> list[list[int]]:

        maxi = 0
        for s, e, c in segments:
            maxi = max(maxi, e)
        track = [[] for _ in range(maxi + 1)]

        for s, e, c in segments:
            track[s].append(c)
            track[e].append(-c)
        
        st_ind = 0
        ans = []
        clr = 0
        for i in range(len(track)):
            if(track[i]):
                if(clr != 0):
                    ans.append([st_ind, i, clr])
                clr += sum(track[i])
                if(clr != 0):
                    st_ind = i
                else:
                    st_ind = 0
        return ans