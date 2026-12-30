class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        lighten = [0]*(n+1)

        for i, v in enumerate(lights):
            if(v > 0): # i missed this condition, thus every position got lightened
                lighten[max(0, i-v)] += 1
                lighten[min(n, i+v+1)] -= 1
        
        for i in range(1, n):
            lighten[i] += lighten[i-1]
        
        dark = []
        left = None

        for i in range(n):
            if(lighten[i] == 0):
                if(left == None):
                    left = i
            if(lighten[i] != 0):
                if(left != None):
                    dark.append(i - left)
                    left = None
        
        if(left != None): #i missed this segment
            dark.append(n-left)
        
        ans = 0
        for e in dark:
            ans += e//3
            if(e%3 != 0):
                ans += 1
        
        return ans

        #TC --> O(n)